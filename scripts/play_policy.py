"""Watch a trained Kinema policy live in MuJoCo's 3D viewer.

Run with the Kinema venv's mjpython (macOS needs mjpython for the viewer), from the kinema-modules folder:

    .venv-kinema/bin/mjpython <repo>/scripts/play_policy.py --run runs/reach
    .venv-kinema/bin/mjpython <repo>/scripts/play_policy.py --run runs/standin_drawer_strong \
        --task-spec <repo>/nist_arena_standin/drawer/task.yaml

One environment, deterministic actions, played at real time (--speed 0.5 for half speed). Each episode
starts from a new seeded reset; the terminal prints whether it succeeded. Close the window to stop.
`--headless --episodes N` runs without a window and only prints the outcomes.
"""

from __future__ import annotations

import argparse
import json
import time
from pathlib import Path

import torch


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="rlkit run dir (with args.json and ckpt/)")
    ap.add_argument("--task-spec", help="task.yaml to play on (default: the one the run was trained on)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--speed", type=float, default=1.0, help="1.0 = real time")
    ap.add_argument("--episodes", type=int, default=0, help="stop after N episodes (0 = until the window closes)")
    ap.add_argument("--headless", action="store_true", help="no window; print outcomes only")
    a = ap.parse_args()
    if a.headless and a.episodes <= 0:
        raise SystemExit("--headless needs --episodes N")

    torch.set_num_threads(1)
    torch.manual_seed(a.seed)

    from rlkit.runs import load_run
    from warpsim.backends.mujoco_cpu import MujocoCpuBackend
    from warpsim.vecenv import KinemaVecEnv

    cfg = ["spec=" + json.dumps(str(Path(a.task_spec).resolve()))] if a.task_spec else None
    _, task, net, norm = load_run(a.run, device="cpu", cfg=cfg)

    class PlayEnv(KinemaVecEnv):
        """Remember the success latch of the episode that is about to be reset."""
        last_success = False

        def _reset_ids(self, ids):
            metrics = self.task.episode_metrics(ids)
            self.last_success = bool(metrics.get("success", torch.tensor([False]))[0])
            super()._reset_ids(ids)

    backend = MujocoCpuBackend(nthread=1, native=False)
    env = PlayEnv(task, backend, 1, seed=a.seed, stagger=False)
    task.common_step_counter = 10**9  # past any training curriculum, as in the hbench shim
    obs = env.reset()
    model, data = backend.model, backend.data(0)
    dt = float(model.opt.timestep) * task.decimation

    viewer = None
    if not a.headless:
        import mujoco.viewer

        viewer = mujoco.viewer.launch_passive(model, data)

    episode, steps, wins = 1, 0, 0
    try:
        while viewer is None or viewer.is_running():
            tick = time.perf_counter()
            with torch.inference_mode():
                s = norm(obs["state"])
                mu = net(s, s, None, obs.get("entities"), obs.get("entity_mask"))[0]
                action = net.deterministic(mu, obs.get("action_mask"))
            obs, _, terminated, truncated, _ = env.step(action)  # auto-resets when the episode ends
            steps += 1
            if viewer is not None:
                viewer.sync()
            if bool(terminated[0]) or bool(truncated[0]):
                ok = env.last_success
                wins += ok
                print(f"episode {episode}: {'success' if ok else 'fail'} after {steps * dt:.2f} s "
                      f"({wins}/{episode})", flush=True)
                if a.episodes and episode >= a.episodes:
                    break
                episode, steps = episode + 1, 0
            if viewer is not None:
                time.sleep(max(0.0, dt / a.speed - (time.perf_counter() - tick)))
    finally:
        if viewer is not None:
            viewer.close()


if __name__ == "__main__":
    main()
