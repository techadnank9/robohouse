import sys, os, json, numpy as np, torch, mujoco
sys.path.insert(0, sys.argv[2])
from g1_can_controller import G1CanHandover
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
cup = m.body(OBJ).id
HAND = "props/hand" in names_all
ids = bodies + ([m.body("props/hand").id] if HAND else []) + [cup]
goal = task.goals["handover"][0].cpu().numpy()
def snap(data):
    d = be.data(0)
    for b in ids:
        p = d.xpos[b]; data.extend([float(p[0]), float(p[2]), float(p[1])] + [float(x) for x in uq(d.xmat[b].reshape(3, 3))])
for ep in range(20):   # first episode that ends in success
    ctl = G1CanHandover(mujoco, m, MODE); data = []; n = 0; ok = False
    for t in range(task.max_episode_steps):
        snap(data); n += 1; z = float(be.data(0).xpos[cup][2])
        _, _, term, trunc, _ = env.step(torch.from_numpy(ctl.act(be.data(0), goal))[None])
        if bool(term[0]) or bool(trunc[0]): ok = bool(term[0]) and z > 0.7; break
    print("episode", ep, "frames", n, "success", ok)
    if ok: break
palm = []
if MODE == "to_palm":
    g = m.geom("props/palm_geom").id; pp = m.geom_pos[g]; palm = [float(pp[0]), float(pp[2] + m.geom_size[g][2]), float(pp[1])]
json.dump(dict(nframes=n, nbodies=len(ids), names=[m.body(b).name for b in ids], geoms=geoms, data=[round(x, 5) for x in data],
               goal=[float(goal[0]), float(goal[2]), float(goal[1])], palm=palm, hand=int(HAND), kind=("cola" if HAND else "bottle") if OBJ == "props/can" else "mug", episode=ep), open(out + "/" + NAME + ".json", "w"))
print("frames", n, "bodies", len(ids), "geoms", len(geoms))
