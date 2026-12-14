"""Unity-rendered video of the scripted G1 can handover: Python steps physics + controller, Kinema's Unity
render player draws each frame (URP shading)."""
import sys, os, numpy as np, torch, mujoco
from pathlib import Path
sys.path.insert(0, os.environ.get("SHIM_DIR", str(Path(__file__).resolve().parents[1] / "examples/kinema_shim")))
from g1_can_controller import G1CanHandover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
from renderlink.client import UnityRenderClient, tree_bodies
from renderlink.video import VideoWriter

spec, out, seconds, seed = sys.argv[1], Path(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
W, H = 1280, 720
task = make_task("spec", spec=spec); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, 1, seed=seed, stagger=False); env.reset(); m = be.model
pos = np.array([0.95, -0.85, 1.30]); tgt = np.array([0.12, 0.0, 0.86])
f = (tgt - pos) / np.linalg.norm(tgt - pos); x = np.cross(f, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, f)
q = np.zeros(4); mujoco.mju_mat2Quat(q, np.stack([x, y, -f], axis=1).flatten())
cam = {"pos": pos.tolist(), "quat": q.tolist(), "fovy_deg": 45.0, "body": -1}
free = [j for j in range(m.njnt) if m.jnt_type[j] == 0]
robot = tree_bodies(m, int(m.jnt_bodyid[free[0]])) if free else []
viewer = UnityRenderClient(m, 1, "", W, H, lod="visual", free_camera=cam, background=(0.60, 0.72, 0.85), shading="urp", glossy_bodies=robot)
writer = VideoWriter(out, W, H, 50.0)
ctl = G1CanHandover(mujoco, m, "full"); ends = 0; hold = 0
try:
    for t in range(round(seconds * 50)):
        a = torch.from_numpy(ctl.act(be.data(0), task.goals["handover"][0].cpu().numpy()))[None]
        _, _, term, trunc, _ = env.step(a)
        s = be.state()
        frame = viewer.render(*task.render_poses(s.xpos, s.xquat))[0].permute(1, 2, 0).numpy()
        writer.write(frame)
        if bool(term[0]) or bool(trunc[0]):
            ends += 1; ctl = G1CanHandover(mujoco, m, "full")
finally:
    writer.close(); viewer.close()
print("video", out, "frames", writer.frames, "episode_ends", ends)
