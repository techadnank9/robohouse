"""Live window: the braced Unitree G1 picks up the mug and holds it at the handover point, over and over.
Scripted controller (examples/kinema_shim/g1_can_controller.py), MuJoCo's own viewer, real-time. Run with
Kinema's mjpython on macOS:  third_party/kinema/kinema-modules/.venv-kinema/bin/mjpython scripts/g1_cup_handover_live.py"""
import sys, time
from pathlib import Path
import mujoco, mujoco.viewer, torch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/kinema_shim"))
from g1_can_controller import G1CanHandover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv

spec = sys.argv[1] if len(sys.argv) > 1 else str(ROOT / "nist_arena/cup_handover_g1/task.yaml")
task = make_task("spec", spec=spec); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, 1, seed=42, stagger=False); env.reset(); m = be.model
dt = float(m.opt.timestep) * task.decimation
ctl = G1CanHandover(mujoco, m, "full"); done = ok = 0
with mujoco.viewer.launch_passive(m, be.data(0), show_left_ui=False, show_right_ui=False) as v:
    v.cam.lookat[:] = [0.18, 0, 0.85]; v.cam.distance = 1.5; v.cam.azimuth = 140; v.cam.elevation = -18
    while v.is_running():
        t0 = time.perf_counter()
        d = be.data(0)
        up = d.xpos[ctl.can][2] > 0.7
        a = torch.from_numpy(ctl.act(d, task.goals["handover"][0].cpu().numpy()))[None]
        _, _, term, trunc, _ = env.step(a)
        v.sync()
        if bool(term[0]) or bool(trunc[0]):
            done += 1; ok += int(bool(term[0]) and up)
            print(f"episodes {done}, handed over {ok}", flush=True)
            ctl = G1CanHandover(mujoco, m, "full"); time.sleep(0.8)
        time.sleep(max(0.0, dt - (time.perf_counter() - t0)))
