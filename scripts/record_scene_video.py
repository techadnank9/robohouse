"""Record a Unity-rendered (Kinema render player, cinematic URP) video of a scripted G1 handover in one scene.
Usage: RENDERLINK_PLAYER=<KinemaRender> KINEMA_CINE_LOOK=<look.json> \
  .venv-kinema/bin/python scripts/record_scene_video.py <task.yaml> <out.mp4> [seconds=12] [ctrl=dex3|clamp] [eye=x,y,z] [target=x,y,z]
"""
import sys
from pathlib import Path
import numpy as np, torch, mujoco
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/kinema_shim"))
from g1_can_controller import G1CanHandover
from g1_dex3_handover import G1Dex3Handover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
from renderlink.client import UnityRenderClient, tree_bodies
from renderlink.video import VideoWriter

spec, out = sys.argv[1], Path(sys.argv[2]); seconds = float(sys.argv[3]) if len(sys.argv) > 3 else 12
ctrl = sys.argv[4] if len(sys.argv) > 4 else "dex3"
eye = np.array([float(v) for v in (sys.argv[5] if len(sys.argv) > 5 else "-0.9,-2.2,1.85").split(",")])
tgt = np.array([float(v) for v in (sys.argv[6] if len(sys.argv) > 6 else "0.55,0.0,0.95").split(",")])
W, H = 1280, 720
task = make_task("spec", spec=spec); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, 1, seed=42, stagger=False); env.reset(); m = be.model
f = (tgt - eye) / np.linalg.norm(tgt - eye); x = np.cross(f, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, f)
q = np.zeros(4); mujoco.mju_mat2Quat(q, np.stack([x, y, -f], axis=1).flatten())
free = [j for j in range(m.njnt) if m.jnt_type[j] == 0]
robot = tree_bodies(m, int(m.jnt_bodyid[free[0]])) if free else []
viewer = UnityRenderClient(m, 1, "", W, H, lod="visual", shading="urp_cinematic", background=(0.6, 0.72, 0.85),
                           glossy_bodies=robot, free_camera={"pos": eye.tolist(), "quat": q.tolist(), "fovy_deg": 42.0, "body": -1})
make = (lambda: G1Dex3Handover(mujoco, m)) if ctrl == "dex3" else (lambda: G1CanHandover(mujoco, m, "full"))
ctl = make(); writer = VideoWriter(out, W, H, 50.0); ends = 0
try:
    for t in range(round(seconds * 50)):
        a = torch.from_numpy(ctl.act(be.data(0), task.goals["handover"][0].cpu().numpy()))[None]
        _, _, term, trunc, _ = env.step(a)
        s = be.state(); writer.write(viewer.render(*task.render_poses(s.xpos, s.xquat))[0].permute(1, 2, 0).numpy())
        if bool(term[0]) or bool(trunc[0]):
            ends += 1; ctl = make()
finally:
    writer.close(); viewer.close()
print("video", out, "frames", writer.frames, "episode_ends", ends)
