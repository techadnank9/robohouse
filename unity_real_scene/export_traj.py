import sys, os, json, numpy as np, torch, mujoco
sys.path.insert(0, sys.argv[2])
from g1_can_controller import G1CanHandover
from g1_dex3_handover import G1Dex3Handover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
out = sys.argv[3]; os.makedirs(out + "/G1", exist_ok=True)
MODE = sys.argv[4] if len(sys.argv) > 4 else "full"; NAME = sys.argv[5] if len(sys.argv) > 5 else "traj"
task = make_task("spec", spec=sys.argv[1]); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, 1, seed=42, stagger=False); env.reset(); m = be.model
P = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)
def uq(R):
    q = np.zeros(4); mujoco.mju_mat2Quat(q, (P @ R @ P).flatten()); return [q[1], q[2], q[3], q[0]]
bodies, geoms = [], []
for g in range(m.ngeom):
    b = int(m.geom_bodyid[g]); name = m.body(b).name
    if m.geom_type[g] != mujoco.mjtGeom.mjGEOM_MESH or name.startswith("props/") or b == 0: continue
    if m.geom_contype[g] != 0 or m.geom_conaffinity[g] != 0: continue
    mid = int(m.geom_dataid[g]); va, vn = m.mesh_vertadr[mid], m.mesh_vertnum[mid]; fa, fn = m.mesh_faceadr[mid], m.mesh_facenum[mid]
    V = m.mesh_vert[va:va + vn]; N = m.mesh_normal[va:va + vn]; F = m.mesh_face[fa:fa + fn]
    R = np.zeros(9); mujoco.mju_quat2Mat(R, m.geom_quat[g]); R = R.reshape(3, 3)
    V = (V @ R.T + m.geom_pos[g]) @ P; N = (N @ R.T) @ P
    fname = f"g{g}.obj"
    with open(f"{out}/G1/{fname}", "w") as f:
        for v in V: f.write(f"v {-v[0]:.6f} {v[1]:.6f} {v[2]:.6f}\n")   # Unity's OBJ importer mirrors x: pre-mirror
        for n in N: f.write(f"vn {-n[0]:.5f} {n[1]:.5f} {n[2]:.5f}\n")
        for a, b_, c in F: f.write(f"f {a+1}//{a+1} {b_+1}//{b_+1} {c+1}//{c+1}\n")
    rgba = m.mat_rgba[m.geom_matid[g]] if m.geom_matid[g] >= 0 else m.geom_rgba[g]
    if b not in bodies: bodies.append(b)
    geoms.append(dict(body=bodies.index(b), obj=fname[:-4], r=float(rgba[0]), g=float(rgba[1]), b=float(rgba[2])))
names_all = [m.body(i).name for i in range(m.nbody)]
OBJ = "props/cup" if "props/cup" in names_all else "props/can"
cup = m.body(OBJ).id; ids = bodies + [cup]
goal = task.goals["handover"][0].cpu().numpy()
def snap(data):
    d = be.data(0)
    for b in ids:
        p = d.xpos[b]; data.extend([float(p[0]), float(p[2]), float(p[1])] + [float(x) for x in uq(d.xmat[b].reshape(3, 3))])
# Capture post-physics poses before Kinema auto-resets a finished episode.
original_post_step = task.post_step
success = False
def record_step(action):
    global success
    original_post_step(action)
    snap(data)
    if MODE == "dex3":
        hand = m.body("props/hand").id
        d = be.data(0); p = d.xpos[hand]
        receiver_data.append([float(p[0]), float(p[2]), float(p[1])] + uq(d.xmat[hand].reshape(3, 3)))
    success = bool(task.episode_metrics(torch.tensor([0]))["success"][0])
task.post_step = record_step
for ep in range(20):
    ctl = G1Dex3Handover(mujoco, m) if MODE == "dex3" else G1CanHandover(mujoco, m, MODE)
    data = []; receiver_data = []; ok = False; success = False
    goal = task.goals["handover"][0].cpu().numpy()
    snap(data)
    if MODE == "dex3":
        hand = m.body("props/hand").id
        d = be.data(0); p = d.xpos[hand]
        receiver_data.append([float(p[0]), float(p[2]), float(p[1])] + uq(d.xmat[hand].reshape(3, 3)))
    for t in range(task.max_episode_steps):
        _, _, term, trunc, info = env.step(torch.from_numpy(ctl.act(be.data(0), goal))[None])
        if bool(term[0]) or bool(trunc[0]):
            ok = bool(term[0]) and success and not bool(info["nan"][0])
            break
    n = len(data) // (len(ids) * 7)
    print("episode", ep, "frames", n, "success", ok)
    if ok: break
if not ok:
    raise RuntimeError("Refusing to export: no successful episode in 20 attempts")
kind = "mug" if OBJ == "props/cup" else "bottle" if MODE == "to_palm" else "can"
shape = {}
if kind == "can":
    g = m.geom("props/can_geom").id
    if m.geom_type[g] != mujoco.mjtGeom.mjGEOM_CYLINDER:
        raise ValueError("Expected a cylinder for props/can_geom")
    shape = dict(object_radius=float(m.geom_size[g][0]), object_height=float(2 * m.geom_size[g][1]))
palm = []
if MODE == "dex3":
    palm = [float(goal[0]), float(goal[2] - .061), float(goal[1])]
if MODE == "to_palm":
    g = m.geom("props/palm_geom").id; pp = m.geom_pos[g]; palm = [float(pp[0]), float(pp[2] + m.geom_size[g][2]), float(pp[1])]
json.dump(dict(nframes=n, nbodies=len(ids), names=[m.body(b).name for b in ids], geoms=geoms, data=[round(x, 5) for x in data],
               goal=[float(goal[0]), float(goal[2]), float(goal[1])], palm=palm, kind=kind, episode=ep, seed=42, success=success, terminated=bool(term[0]), truncated=bool(trunc[0]),
               object_body=OBJ, control_dt=float(task.ctrl_dt), controller=("g1_dex3_handover:full" if MODE == "dex3" else "g1_can_controller:" + MODE), receiving_hand_poses=(receiver_data if MODE == "dex3" else []), **shape), open(out + "/" + NAME + ".json", "w"))
print("frames", n, "bodies", len(ids), "geoms", len(geoms))
