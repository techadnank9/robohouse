"""LIVE Unity window of the LEARNED policy training on the H200: pulls the run's latest checkpoint from the GPU VM
every few episodes, so you watch the policy improve. MuJoCo (Kinema) steps physics; Unity draws.
Usage: RENDERLINK_PLAYER=scripts/kinema_player_big.sh HB_SHADING=urp_cinematic \
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/unity_policy_live.py [run=can_learn_gpu_s1] [minutes]
"""
import json, os, subprocess, sys, time
from pathlib import Path
import numpy as np, torch, mujoco
ROOT = Path(__file__).resolve().parents[1]
from rlkit.runs import load_run
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
from renderlink.client import UnityRenderClient, tree_bodies

run = sys.argv[1] if len(sys.argv) > 1 else "can_learn_gpu_s1"
minutes = float(sys.argv[2]) if len(sys.argv) > 2 else 30
VM, KEY = os.environ.get("HBENCH_VM", "hbench@204.12.190.200"), str(Path.home() / ".ssh/hbench_nebius")
REMOTE = f"Documents/robohouse-hbench/third_party/kinema/kinema-modules/runs/{run}"
local = ROOT / ".codex-logs/gpu_ckpt" / run; (local / "ckpt").mkdir(parents=True, exist_ok=True)
spec = str(ROOT / os.environ.get("HB_SPEC", "nist_arena/can_handover_g1_learn/task.yaml"))


def fetch():
    if os.environ.get("HB_LOCAL_RUN"):
        _, _, net, norm = load_run(os.environ["HB_LOCAL_RUN"], cfg=["spec=" + json.dumps(spec)])
        return net, norm, "local run " + os.environ["HB_LOCAL_RUN"]
    for f in ("args.json", "ckpt/latest.pt"):
        subprocess.run(["scp", "-q", "-i", KEY, f"{VM}:{REMOTE}/{f}", str(local / f)], check=False, timeout=120)
    it = "?"
    try:
        out = subprocess.run(["ssh", "-i", KEY, VM, f"tail -1 {REMOTE}/train_log.jsonl"], capture_output=True, text=True, timeout=60).stdout
        d = json.loads(out); it = f"iter {d['iter']}, train success {100 * d['ep_success']:.1f}%"
    except Exception:
        pass
    _, _, net, norm = load_run(str(local), cfg=["spec=" + json.dumps(spec)])
    return net, norm, it


net, norm, info = fetch(); print("loaded", run, info, flush=True)
_, task, _, _ = load_run(os.environ.get("HB_LOCAL_RUN") or str(local), cfg=["spec=" + json.dumps(spec)])
be = MujocoCpuBackend(nthread=1); env = KinemaVecEnv(task, be, 1, seed=7, stagger=False); obs = env.reset(); m = be.model
eye = np.array([float(v) for v in os.environ.get("HB_EYE", "0.95,-0.95,1.35").split(",")]); tgt = np.array([0.18, 0.0, 0.88])
f = (tgt - eye) / np.linalg.norm(tgt - eye); x = np.cross(f, [0, 0, 1]); x /= np.linalg.norm(x); y = np.cross(x, f)
q = np.zeros(4); mujoco.mju_mat2Quat(q, np.stack([x, y, -f], axis=1).flatten())
free = [j for j in range(m.njnt) if m.jnt_type[j] == 0]
robot = tree_bodies(m, int(m.jnt_bodyid[free[0]])) if free else []
viewer = UnityRenderClient(m, 1, "", 1280, 720, lod="visual", shading=os.environ.get("HB_SHADING", "urp"),
                           background=(0.60, 0.72, 0.85), glossy_bodies=robot, teleop=True,
                           free_camera={"pos": eye.tolist(), "quat": q.tolist(), "fovy_deg": 45.0, "body": -1})
dt = float(m.opt.timestep) * task.decimation; episodes = succ = 0; t_end = time.time() + minutes * 60
try:
    with torch.inference_mode():
        while time.time() < t_end:
            t0 = time.time()
            obs, r, term, trunc, _ = env.step(net.actor(norm(obs["state"])))
            s = be.state(); viewer.render(*task.render_poses(s.xpos, s.xquat))
            if bool(term[0]) or bool(trunc[0]):
                episodes += 1; succ += int(bool(term[0]) and float(r[0]) > 1.0)
                
                print(f"episode {episodes}: {'END' if term[0] else 'timeout'} | checkpoint {info}", flush=True)
                if episodes % int(os.environ.get("HB_REFRESH", "3")) == 0:
                    net, norm, info = fetch(); print("refreshed checkpoint:", info, flush=True)
            time.sleep(max(0.0, dt - (time.time() - t0)))
finally:
    viewer.close()
