"""Collect successful noisy expert episodes; optionally label policy rollouts (DAgger)."""
import argparse
import json
from pathlib import Path
import numpy as np
import mujoco
from bc_common import SPEC, environment, reset, success, torch
from g1_can_controller import G1CanHandover
from rlkit.runs import load_run


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out', required=True)
    p.add_argument('--episodes', type=int, default=200)
    p.add_argument('--seed', type=int, default=0)
    p.add_argument('--noise', type=float, default=0.0)
    p.add_argument('--task-spec', default=str(SPEC))
    p.add_argument('--policy', help='DAgger: execute a mixture of this policy and expert')
    p.add_argument('--expert-prob', type=float, default=0.5)
    p.add_argument('--keep-failed', action='store_true', help='DAgger only: keep expert labels on failed rollouts too')
    a = p.parse_args()
    if a.keep_failed and not a.policy:
        p.error('--keep-failed is only for DAgger')
    env = environment(a.seed, a.task_spec)
    net = norm = None
    if a.policy:
        _, _, net, norm = load_run(a.policy)
    states, actions, episode_ids, records = [], [], [], []
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    try:
        for ep in range(a.episodes):
            seed = a.seed + ep
            rng = np.random.default_rng(seed)
            obs = reset(env, seed)
            ctl = G1CanHandover(mujoco, env.backend.model, 'full')
            ss, aa = [], []
            for step in range(env.max_steps):
                expert = ctl.act(env.backend.data(0), env.task.goals['handover'][0].numpy())
                ss.append(obs['state'][0].numpy().copy()); aa.append(expert.copy())
                action = expert.copy()
                if net is not None and rng.random() > a.expert_prob:
                    with torch.no_grad():
                        action = net.actor(norm(obs['state']))[0].numpy()
                action = action + rng.normal(0, a.noise, action.shape)
                obs, _, term, trunc, _ = env.step(torch.tensor(action[None], dtype=torch.float32))
                if bool(term[0] | trunc[0]):
                    break
            ok = success(env)
            records.append(dict(seed=seed, success=ok, steps=step+1))
            if ok or a.keep_failed:
                states.extend(ss); actions.extend(aa); episode_ids.extend([seed]*len(ss))
            if (ep+1) % 10 == 0:
                print(json.dumps(dict(episodes=ep+1, successes=sum(r['success'] for r in records), pairs=len(states))), flush=True)
    finally:
        env.backend.close()
    out.with_suffix('.trials.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records))
    if not states:
        raise RuntimeError('No successful episodes collected')
    np.savez_compressed(out, state=np.asarray(states, dtype=np.float32), action=np.asarray(actions, dtype=np.float32),
                        episode=np.asarray(episode_ids), metadata=json.dumps(vars(a)))

if __name__ == '__main__':
    main()
