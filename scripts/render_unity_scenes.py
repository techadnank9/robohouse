"""Unity-rendered videos of the Unitree G1 picking up an object and handing it over, several scenes and cameras.
Python steps MuJoCo physics + the scripted controller; Kinema's Unity render player draws every frame.
Usage: RENDERLINK_PLAYER=<KinemaRender.app/Contents/MacOS/KinemaRender> \
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/render_unity_scenes.py <out_dir> [seconds] [shading]
"""
import os, sys
from pathlib import Path
import numpy as np, torch, mujoco
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "examples/kinema_shim"))
from g1_can_controller import G1CanHandover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
from renderlink.client import UnityRenderClient, tree_bodies
from renderlink.video import VideoWriter

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
seconds = float(sys.argv[2]) if len(sys.argv) > 2 else 8.0
shading = sys.argv[3] if len(sys.argv) > 3 else "urp"
W, H = 1280, 720
SCENES = {"mug": "nist_arena/cup_handover_g1/task.yaml", "can": "nist_arena/can_handover_g1/task.yaml"}
CAMS = {  # name: (eye, target, background rgb)
    "side":     ([0.95, -0.85, 1.30], [0.12, 0.00, 0.86], (0.60, 0.72, 0.85)),
    "person":   ([0.95,  0.05, 1.15], [0.10, 0.00, 0.88], (0.85, 0.80, 0.72)),
    "overhead": ([0.30, -0.25, 1.95], [0.15, 0.00, 0.80], (0.30, 0.33, 0.38)),
    "low":      ([0.70,  0.75, 0.80], [0.12, 0.00, 0.90], (0.92, 0.92, 0.94)),
}

def cam(eye, tgt):
    eye, tgt = np.array(eye, float), np.array(tgt, float)
    f = (tgt - eye) / np.linalg.norm(tgt - eye); x = np.cross(f, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, f)
    q = np.zeros(4); mujoco.mju_mat2Quat(q, np.stack([x, y, -f], axis=1).flatten())
    return {"pos": eye.tolist(), "quat": q.tolist(), "fovy_deg": 45.0, "body": -1}

for scene, spec in SCENES.items():
    if not (ROOT / spec).exists() or scene not in os.environ.get("HB_SCENES", "mug,can"):
        continue
    for cname, (eye, tgt, bg) in CAMS.items():
        if cname not in os.environ.get("HB_CAMS", ",".join(CAMS)):
            continue
        task = make_task("spec", spec=str(ROOT / spec)); be = MujocoCpuBackend(nthread=1)
        env = KinemaVecEnv(task, be, 1, seed=42, stagger=False); env.reset(); m = be.model
        free = [j for j in range(m.njnt) if m.jnt_type[j] == 0]
        robot = tree_bodies(m, int(m.jnt_bodyid[free[0]])) if free else []
        viewer = UnityRenderClient(m, 1, "", W, H, lod="visual", free_camera=cam(eye, tgt), background=bg,
                                   shading=shading, glossy_bodies=robot)
        path = out / f"g1_{scene}_handover_{cname}.mp4"
        writer = VideoWriter(path, W, H, 50.0)
        ctl = G1CanHandover(mujoco, m, "full"); ends = 0
        try:
            for t in range(round(seconds * 50)):
                a = torch.from_numpy(ctl.act(be.data(0), task.goals["handover"][0].cpu().numpy()))[None]
                _, _, term, trunc, _ = env.step(a)
                s = be.state()
                writer.write(viewer.render(*task.render_poses(s.xpos, s.xquat))[0].permute(1, 2, 0).numpy())
                if bool(term[0]) or bool(trunc[0]):
                    ends += 1; ctl = G1CanHandover(mujoco, m, "full")
        finally:
            writer.close(); viewer.close()
        print("video", path.name, "frames", writer.frames, "episode_ends", ends, flush=True)
