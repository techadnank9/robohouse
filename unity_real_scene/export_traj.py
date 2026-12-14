import sys, os, json, numpy as np, torch, mujoco
sys.path.insert(0, sys.argv[2])
from g1_can_controller import G1CanHandover
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv
out = sys.argv[3]; os.makedirs(out + "/G1", exist_ok=True)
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
cup = m.body("props/cup").id; ids = bodies + [cup]
ctl = G1CanHandover(mujoco, m, "full"); data = []; goal = task.goals["handover"][0].cpu().numpy()
def snap():
    d = be.data(0)
    for b in ids:
        p = d.xpos[b]; data.extend([float(p[0]), float(p[2]), float(p[1])] + [float(x) for x in uq(d.xmat[b].reshape(3, 3))])
n = 0
for t in range(400):
    snap(); n += 1
    _, _, term, trunc, _ = env.step(torch.from_numpy(ctl.act(be.data(0), goal))[None])
    if bool(term[0]) or bool(trunc[0]): print("end", t, "term", bool(term[0])); break
json.dump(dict(nframes=n, nbodies=len(ids), names=[m.body(b).name for b in ids], geoms=geoms, data=[round(x, 5) for x in data],
               goal=[float(goal[0]), float(goal[2]), float(goal[1])]), open(out + "/traj.json", "w"))
print("frames", n, "bodies", len(ids), "geoms", len(geoms))
