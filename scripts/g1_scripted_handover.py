"""Scripted two-arm pick-up and handover for the braced Unitree G1 on nist_arena_standin/can_handover_g1.
A waypoint sequence for both wrists (raise, reach either side of the can, close in, squeeze, lift to the
handover point), turned into joint targets by damped least-squares IK on the commanded arm pose. No learning.
usage: g1_scripted_handover.py <task.yaml> <n_envs> <seed> [mode]    mode: full | firm_squeeze | no_raise"""
import sys, os, json, torch, numpy as np, mujoco
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv

spec, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); mode = sys.argv[4] if len(sys.argv) > 4 else "full"
SQ = float(os.environ.get("SQ", "0.05" if mode != "firm_squeeze" else "0.02"))   # commanded wrist-point distance from the can axis while clamping
WIDE = float(os.environ.get("WIDE", "0.17")); STEP = float(os.environ.get("STEP", "0.012")); LIFTSTEP = float(os.environ.get("LIFTSTEP", "0.004"))
task = make_task("spec", spec=spec); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, n, seed=seed, stagger=False); env.reset()
m = be.model; kd = mujoco.MjData(m)
J = ("shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow", "wrist_roll", "wrist_pitch", "wrist_yaw")
arms = {}
for side in ("left", "right"):
    jn = [m.joint(f"{side}_{j}_joint").id for j in J]
    arms[side] = dict(q=np.array([m.jnt_qposadr[j] for j in jn]), v=np.array([m.jnt_dofadr[j] for j in jn]),
                      lo=m.jnt_range[jn, 0], hi=m.jnt_range[jn, 1], body=m.body(f"{side}_wrist_yaw_link").id)
OFF = np.array([float(os.environ.get("OFFX", "0.02")), 0.0, 0.0])   # centre of the wrist link collision box (the hand shell does not collide)
key = m.key_qpos[m.key("stand").id].copy()
home = {s: key[a["q"]].copy() for s, a in arms.items()}
can_b = m.body("props/can").id
steps = int(round(task.spec["episode_seconds"] / task.spec["control_dt"])) if hasattr(task, "spec") else 250

def point(q_full, a):
    kd.qpos[:] = q_full; mujoco.mj_kinematics(m, kd); mujoco.mj_comPos(m, kd)
    p = kd.xpos[a["body"]] + kd.xmat[a["body"]].reshape(3, 3) @ OFF
    jp = np.zeros((3, m.nv)); mujoco.mj_jac(m, kd, jp, None, p, a["body"])
    return p.copy(), jp[:, a["v"]]

qcmd = {s: np.tile(home[s], (n, 1)) for s in arms}
phase = np.zeros(n, int); timer = np.zeros(n, int); ok = np.zeros(n, bool); done = np.zeros(n, bool); t_ok = np.full(n, np.nan)
FWD = float(os.environ.get('FWD', '0.015'))   # wrists slightly ahead of the can's axis so it cannot squirt forward
GH = float(os.environ.get('GH', '0.04'))   # clamp this far above the can's centre, clear of the table
canz = np.zeros(n); best = np.full(n, 9.0); held = np.zeros(n, int); HOLD = int(os.environ.get('HOLD', '15')); lifted = np.zeros(n); lift_bias = float(os.environ.get("LIFTBIAS", "0.0"))
for t in range(steps):
    act = np.zeros((n, 14), np.float32)
    for i in range(n):
        d = be.data(i); can = d.xpos[can_b].copy(); goal = task.goals["handover"][i].cpu().numpy()
        meas = {s: d.xpos[a["body"]] + d.xmat[a["body"]].reshape(3, 3) @ OFF for s, a in arms.items()}
        p = phase[i]; tg = {}; step = STEP
        for s, sg in (("left", 1.0), ("right", -1.0)):
            if p == 0:   tg[s] = np.array([meas[s][0] if t == 0 else 0.02, sg * 0.24, 0.90])        # raise clear of the table
            elif p == 1: tg[s] = np.array([can[0], sg * WIDE, 0.90])                                 # forward, wide
            elif p == 2: tg[s] = np.array([can[0] + FWD, sg * WIDE, can[2] + GH])                               # down beside the can
            elif p == 3: tg[s] = np.array([can[0] + FWD, can[1] + sg * SQ, can[2] + GH])                        # close in and squeeze
            else:        tg[s] = np.array([goal[0] + FWD, goal[1] + sg * SQ, goal[2] + GH + lift_bias]); step = LIFTSTEP   # carry to the handover point
        if mode == "no_raise" and p == 0: phase[i] = 2
        err = max(np.linalg.norm(meas[s] - tg[s]) for s in arms)
        timer[i] += 1
        if p == 0 and (err < 0.04 or timer[i] > 60): phase[i] = 1; timer[i] = 0
        elif p == 1 and (err < 0.04 or timer[i] > 60): phase[i] = 2; timer[i] = 0
        elif p == 2 and (err < 0.03 or timer[i] > 60): phase[i] = 3; timer[i] = 0
        elif p == 3:
            touching = {m.body(m.geom_bodyid[c.geom1]).name if m.geom_bodyid[c.geom2] == can_b else m.body(m.geom_bodyid[c.geom2]).name
                        for c in d.contact[:d.ncon] if can_b in (m.geom_bodyid[c.geom1], m.geom_bodyid[c.geom2])}
            both = any(b.startswith("left_") for b in touching) and any(b.startswith("right_") for b in touching)
            held[i] = held[i] + 1 if both else 0
            if held[i] >= HOLD or timer[i] > 150: phase[i] = 4; timer[i] = 0
        qf = d.qpos.copy()
        for k, (s, a) in enumerate(arms.items()):
            qf[a["q"]] = qcmd[s][i]
        for k, (s, a) in enumerate(arms.items()):
            pc, jac = point(qf, a)
            dx = tg[s] - pc; nrm = np.linalg.norm(dx)
            if nrm > step: dx *= step / nrm
            dq = jac.T @ np.linalg.solve(jac @ jac.T + 1e-3 * np.eye(3), dx)
            qcmd[s][i] = np.clip(qcmd[s][i] + dq, a["lo"], a["hi"])
            act[i, 7 * k:7 * k + 7] = (qcmd[s][i] - home[s]) / 0.8
        if i == 0 and os.environ.get("TRACE") and t % 10 == 0:
            cons = sorted({(m.body(m.geom_bodyid[c.geom1]).name, m.body(m.geom_bodyid[c.geom2]).name) for c in d.contact[:d.ncon] if can_b in (m.geom_bodyid[c.geom1], m.geom_bodyid[c.geom2])})
            print(t, "ph", p, "L", meas["left"].round(2), "R", meas["right"].round(2), "can", can.round(3), "pelvis z", round(float(d.xpos[m.body('pelvis').id][2]), 2), cons)
        if i == 0 and os.environ.get("DIAG") and t in (150, 200):
            allc = sorted({(m.body(m.geom_bodyid[c.geom1]).name, m.body(m.geom_bodyid[c.geom2]).name) for c in d.contact[:d.ncon]})
            print("t", t, "contacts:", [c for c in allc if "ankle" not in c[0] and "ankle" not in c[1]])
            for s_, a_ in arms.items():
                pc, _ = point(qf, a_)
                print("  ", s_, "commanded point", pc.round(3), "measured", meas[s_].round(3), "target", tg[s_].round(3), "q at limit:", [J[k] for k in range(7) if qcmd[s_][i][k] <= a_["lo"][k] + 1e-4 or qcmd[s_][i][k] >= a_["hi"][k] - 1e-4],
                      "cmd-meas joint err", (qcmd[s_][i] - d.qpos[a_["q"]]).round(2))
        canz[i] = can[2]
        if done[i]: continue
        lifted[i] = max(lifted[i], can[2]); best[i] = min(best[i], float(np.linalg.norm(can - goal)))

    obs, r, term, trunc, info = env.step(torch.tensor(np.clip(act, -1.5, 1.5)))
    if t == 0 and os.environ.get("TRACE"): print("info keys", {k: (v.shape if hasattr(v, "shape") else type(v).__name__) for k, v in info.items()})
    # The task ends an episode early in two cases only: success (held 10 steps) or the can dropping below
    # 0.6 m. The env resets at once, so success is read as "terminated while the can was still up".
    for i in range(n):
        if done[i]: continue
        if bool(term[i]) and canz[i] > 0.7: ok[i] = True; t_ok[i] = (t + 1) * 0.02
        if bool(term[i]) or bool(trunc[i]): done[i] = True
    if done.all(): break
print(json.dumps({"mode": mode, "seed": seed, "episodes": n, "success": int(ok.sum()), "median_time_s": None if not ok.any() else round(float(np.nanmedian(t_ok)), 2),
                  "lifted_3cm": int((lifted > 0.781 + 0.03).sum()), "closest_to_goal_m": np.round(np.sort(best), 3).tolist()[:12], "final_phase_counts": np.bincount(phase, minlength=5).tolist()}))
