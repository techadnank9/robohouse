"""Auditable CPU cup experiments; run with Kinema's Python environment.

Evaluations write one record per episode to trials.jsonl (diagnostic schema,
not an hbench run). Collection uses the reference controller; inference with
--run uses only the learned network. No vendor files are modified.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import mujoco
import numpy as np
import torch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/kinema_shim"))
from g1_can_controller import G1CanHandover
from rlkit.ppo import PPOConfig, PPOTrainer
from rlkit.runs import load_run
from taskdef.tasks.registry import make_task
from warpsim.backends import make_backend
from warpsim.vecenv import KinemaVecEnv


def summarize(path):
    rows = [json.loads(s) for s in Path(path).read_text().splitlines()]
    keys = ("success", "return", "length", "max_lift", "min_give", "both_steps", "reach_l", "reach_r")
    return {"episodes": len(rows), **{k: float(np.mean([r[k] for r in rows])) for k in keys}}


def rollout(args):
    torch.manual_seed(1)
    if args.run:
        _, task, net, norm = load_run(args.run, "cpu", args.ckpt)
    else:
        task = make_task("spec", "state", spec=str(Path(args.spec).resolve()))
    backend = make_backend("mujoco_cpu", 4)
    env = KinemaVecEnv(task, backend, args.envs, seed=args.seed, stagger=False)
    if not args.run and not args.script:
        trainer = PPOTrainer(env, PPOConfig(hidden=(128, 128)), Path(args.out) / "initial", device="cpu", stats=())
        net, norm = trainer.net, trainer.norm
    obs = env.reset()
    controllers = [G1CanHandover(mujoco, backend.model) for _ in range(args.envs)] if args.script or args.dagger else []
    rows = [dict(env=i, seed=args.seed, success=False, return_=0., length=0,
                 max_lift=0., min_give=1e9, both_steps=0, reach_l=0., reach_r=0., terms={}) for i in range(args.envs)]
    active = np.ones(args.envs, dtype=bool)
    states, actions = [[] for _ in rows], [[] for _ in rows]
    captured = {}
    compute = task.compute

    def measure(s, action):
        values = task._quantities(s, set(range(len(task.q_names))))
        captured["q"] = {k: v.detach().cpu().numpy().copy() for k, v in zip(task.q_names, values)}
        result = compute(s, action)
        captured["success"] = task.reached.cpu().numpy().copy()
        return result

    task.compute = measure
    with torch.no_grad():
        for _ in range(task.max_episode_steps):
            if args.script or args.dagger:
                expert = torch.from_numpy(np.stack([c.act(backend.data(i), task.goals["handover"][i].numpy()) for i, c in enumerate(controllers)]))
                if args.collect:
                    for i in np.flatnonzero(active):
                        states[i].append(obs["state"][i].numpy().copy())
                        actions[i].append(expert[i].numpy().copy())
            if args.script:
                # Perturb executions only, retaining clean expert labels.
                act = expert + args.noise * torch.randn_like(expert)
            else:
                s = norm(obs["state"])
                act = net.deterministic(net(s, s)[0])
            obs, reward, term, trunc, info = env.step(act)
            q = captured["q"]
            for i in np.flatnonzero(active):
                r = rows[i]
                r["return_"] += float(reward[i]); r["length"] += 1
                r["success"] = bool(captured["success"][i])
                r["max_lift"] = max(r["max_lift"], float(q["lift"][i]))
                r["min_give"] = min(r["min_give"], float(q["give"][i]))
                r["both_steps"] += int(q["touch_l"][i] and q["touch_r"][i])
                r["reach_l"] += float(q["reach_l"][i]); r["reach_r"] += float(q["reach_r"][i])
                for k, v in info["terms"].items():
                    r["terms"][k] = r["terms"].get(k, 0.) + float(v[i])
                if term[i] or trunc[i]:
                    active[i] = False
            if not active.any():
                break
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    for r in rows:
        r["return"] = r.pop("return_")
        for k in ("reach_l", "reach_r"):
            r[k] /= r["length"]
    (out / "trials.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (out / "args.json").write_text(json.dumps(vars(args), indent=2))
    if args.collect:
        good = [i for i, r in enumerate(rows) if r["success"] or args.dagger]
        if not good:
            raise RuntimeError("No successful expert demonstrations")
        np.savez_compressed(out / "demos.npz", states=np.concatenate([states[i] for i in good]),
                            actions=np.concatenate([actions[i] for i in good]),
                            lengths=np.array([len(states[i]) for i in good]))
    print(json.dumps(summarize(out / "trials.jsonl")), flush=True)
    backend.close()


def warmstart(args):
    """Fit a neural actor to demonstrations, then save an ordinary rlkit checkpoint."""
    torch.manual_seed(args.seed)
    task = make_task("spec", "state", spec=str(Path(args.spec).resolve()))
    backend = make_backend("mujoco_cpu", 1)
    env = KinemaVecEnv(task, backend, 1, seed=args.seed, stagger=False)
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    cfg = PPOConfig(hidden=(128, 128), init_std=0.03, std_type="log")
    tr = PPOTrainer(env, cfg, out, device="cpu", stats=())
    if args.run:
        tr.init_from(Path(args.run) / "ckpt/final.pt")
    data = np.load(args.demos)
    s, a = torch.from_numpy(data["states"]), torch.from_numpy(data["actions"])
    tr.norm.update(s); tr.critic_norm.update(s)
    normalized = tr.norm(s)
    opt = torch.optim.Adam(tr.net.actor.parameters(), lr=0.001)
    for step in range(args.updates):
        idx = torch.randint(len(s), (512,))
        loss = (tr.net.actor(normalized[idx]) - a[idx]).square().mean()
        opt.zero_grad(); loss.backward(); opt.step()
        if step % 500 == 0:
            print(json.dumps({"bc_update": step, "mse": float(loss.detach())}), flush=True)
    tr.save("final")
    (out / "args.json").write_text(json.dumps({"task": "spec", "variant": "state", "cfg": ["spec=" + json.dumps(str(Path(args.spec).resolve()))]}))
    (out / "warmstart.json").write_text(json.dumps(vars(args), indent=2))
    backend.close()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode", choices=("rollout", "warmstart", "summarize"))
    p.add_argument("--spec", default="nist_arena/cup_handover_g1_learn/task.yaml")
    p.add_argument("--run"); p.add_argument("--ckpt")
    p.add_argument("--out", required=True)
    p.add_argument("--envs", type=int, default=32)
    p.add_argument("--seed", type=int, default=1000)
    p.add_argument("--script", action="store_true")
    p.add_argument("--collect", action="store_true")
    p.add_argument("--dagger", action="store_true", help="execute network; collect shadow expert labels even on failed episodes")
    p.add_argument("--noise", type=float, default=0.)
    p.add_argument("--demos"); p.add_argument("--updates", type=int, default=3000)
    args = p.parse_args()
    torch.set_num_threads(1)
    if args.mode == "summarize":
        print(json.dumps(summarize(Path(args.out) / "trials.jsonl")))
    elif args.mode == "warmstart":
        warmstart(args)
    else:
        rollout(args)


if __name__ == "__main__":
    main()
