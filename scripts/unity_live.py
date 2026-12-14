"""LIVE Unity window: the Unitree G1 picks up the object and hands it to the person, looping in real time.
MuJoCo (via Kinema) steps physics + the scripted grasp/handover controller; the Unity player draws each frame in
its own on-screen window.
Usage: RENDERLINK_PLAYER=<KinemaRender.app/Contents/MacOS/KinemaRender> \
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/unity_live.py [mug|can|dex3] [minutes]
"""
import sys, time
from pathlib import Path
import numpy as np, torch, mujoco
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/kinema_shim"))
from g1_can_controller import G1CanHandover
from g1_dex3_handover import G1Dex3Handover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
from renderlink.client import UnityRenderClient, UnityLauncher, tree_bodies

scene = sys.argv[1] if len(sys.argv) > 1 else "mug"
minutes = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
spec = ROOT / {"dex3": "nist_arena/can_hand_g1_dex3/task.yaml", "mug": "nist_arena/cup_handover_g1/task.yaml", "can": "nist_arena/can_handover_g1/task.yaml"}.get(scene, f"nist_arena/cup_handover_g1_{scene}/task.yaml")
task = make_task("spec", spec=str(spec)); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, 1, seed=42, stagger=False); env.reset(); m = be.model
import os
eye = np.array([float(v) for v in os.environ.get("HB_EYE", "-1.6,-2.9,2.3").split(",")]); tgt = np.array([0.75, 0.15, 1.0])
f = (tgt - eye) / np.linalg.norm(tgt - eye); x = np.cross(f, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, f)
q = np.zeros(4); mujoco.mju_mat2Quat(q, np.stack([x, y, -f], axis=1).flatten())
free = [j for j in range(m.njnt) if m.jnt_type[j] == 0]
robot = tree_bodies(m, int(m.jnt_bodyid[free[0]])) if free else []
viewer = UnityRenderClient(m, 1, "", 1280, 720, lod="visual", shading=__import__("os").environ.get("HB_SHADING","urp"), background=(0.60, 0.72, 0.85),
                           free_camera={"pos": eye.tolist(), "quat": q.tolist(), "fovy_deg": 45.0, "body": -1},
                           glossy_bodies=robot, teleop=True)
last_success = False
original_post_step = task.post_step
def record_success(action):
    global last_success
    original_post_step(action)
    last_success = bool(task.episode_metrics(torch.tensor([0]))["success"][0])
task.post_step = record_success
dt = float(m.opt.timestep) * task.decimation
ctl = (G1Dex3Handover if scene == "dex3" else G1CanHandover)(mujoco, m, "full"); episodes = handed = 0; t_end = time.time() + minutes * 60
try:
    while time.time() < t_end:
        t0 = time.time()
        a = torch.from_numpy(ctl.act(be.data(0), task.goals["handover"][0].cpu().numpy()))[None]
        _, _, term, trunc, info = env.step(a)
        s = be.state(); viewer.render(*task.render_poses(s.xpos, s.xquat))
        if bool(term[0]) or bool(trunc[0]):
            episodes += 1; handed += int(last_success and not bool(info["nan"][0]))
            print(f"episodes {episodes}, handed over {handed}", flush=True)
            ctl = (G1Dex3Handover if scene == "dex3" else G1CanHandover)(mujoco, m, "full")
        time.sleep(max(0.0, dt - (time.time() - t0)))
finally:
    viewer.close()
