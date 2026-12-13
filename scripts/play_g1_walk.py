"""Watch the Unitree G1 walk live in MuJoCo's 3D viewer, on the same seeded trials hbench scores.

Uses the g1_walk adapter unchanged (Unitree's pretrained policy, same terrain and seeds as `hbench run`), so
trial k of a task here is trial k in that task's scorecard. Needs `bash scripts/fetch_g1.sh` first.
macOS needs mjpython for the viewer:

    .venv/bin/mjpython scripts/play_g1_walk.py                      # curb_step, 0.5 m/s
    .venv/bin/mjpython scripts/play_g1_walk.py --task ramp_traverse --controller rl_walk_0.8
    .venv/bin/python   scripts/play_g1_walk.py --headless --trials 5

Tasks: walk_flat, curb_step, ramp_traverse, step_field, walk_push. Each trial opens its own window (the
terrain, and so the MuJoCo model, changes per trial); the terminal prints the outcome. Close the window to stop.
"""

from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from hbench.adapters.g1_walk import DECIM, SIM_DT, G1WalkAdapter  # noqa: E402
from hbench.suite import load_suite  # noqa: E402
from hbench.types import trial_seed  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--suite", default=str(REPO / "suites/g1_walk.yaml"))
    ap.add_argument("--task", default="curb_step")
    ap.add_argument("--controller", default="rl_walk_0.5", choices=["rl_walk_0.5", "rl_walk_0.8"])
    ap.add_argument("--first-trial", type=int, default=0)
    ap.add_argument("--trials", type=int, default=0, help="stop after N trials (0 = until the window is closed)")
    ap.add_argument("--speed", type=float, default=1.0, help="1.0 = real time")
    ap.add_argument("--headless", action="store_true", help="no window; print outcomes only")
    a = ap.parse_args()
    if a.headless and a.trials <= 0:
        raise SystemExit("--headless needs --trials N")

    suite = load_suite(a.suite)
    ids = [t.id for t in suite.tasks]
    if a.task not in ids:
        raise SystemExit(f"--task must be one of {ids}")
    index = ids.index(a.task)
    task = suite.tasks[index]
    adapter = G1WalkAdapter(controller=a.controller)
    dt = SIM_DT * DECIM

    k, wins, played = a.first_trial, 0, 0
    while True:
        seed = trial_seed(suite.base_seed, index, k)
        adapter.reset(task, seed)
        sampled = {key: v for key, v in adapter.events[0].items() if key not in ("t", "type")}
        viewer = None
        if not a.headless:
            import mujoco.viewer

            viewer = mujoco.viewer.launch_passive(adapter.m, adapter.d)
            viewer.cam.lookat[:] = [1.5, 0.0, 0.6]
            viewer.cam.distance, viewer.cam.azimuth, viewer.cam.elevation = 5.0, 120, -15
        closed = False
        while not adapter._done:
            tick = time.perf_counter()
            adapter.step()
            if viewer is not None:
                if not viewer.is_running():
                    closed = True
                    break
                viewer.sync()
                time.sleep(max(0.0, dt / a.speed - (time.perf_counter() - tick)))
        if viewer is not None:
            if not closed:
                time.sleep(1.0)  # hold the final pose for a moment
            viewer.close()
        if closed:
            break
        played += 1
        wins += adapter.success
        outcome = "success" if adapter.success else f"fail ({adapter.reason})"
        print(f"{a.task} trial {k} seed {seed} {sampled}: {outcome} at {adapter.t:.2f} s "
              f"({wins}/{played})", flush=True)
        k += 1
        if a.trials and played >= a.trials:
            break


if __name__ == "__main__":
    main()
