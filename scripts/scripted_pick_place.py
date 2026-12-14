"""Scripted pick-and-place on Kinema's built-in PickPlace task (Panda with gripper): a waypoint state machine
that sends end-effector deltas and a gripper command through the task's own IK helper. No learning.
usage: scripted_pick_place.py <n_envs> <seed> [mode]   mode: full | no_align (skip the hover-above step, a weaker baseline)"""
import sys, json, torch, numpy as np, mujoco
from taskdef.tasks.registry import make_task
from warpsim.backends.mujoco_cpu import MujocoCpuBackend
from warpsim.vecenv import KinemaVecEnv

n, seed = int(sys.argv[1]), int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else "full"
verbose = len(sys.argv) > 4
task = make_task("pickplace"); be = MujocoCpuBackend(nthread=1)
env = KinemaVecEnv(task, be, n, seed=seed, stagger=False); env.reset()
m = be.model; site = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_SITE, "robot/grasp_site")
cq = task.cube_q; steps = int(task.cfg.episode_length_s / (task.cfg.timestep * task.cfg.decimation))
phase = np.zeros(n, int); timer = np.zeros(n, int); done = np.zeros(n, bool); ok = np.zeros(n, bool); t_ok = np.full(n, np.nan)
fresh = torch.ones(n, dtype=torch.bool); zlift = np.full(n, np.nan); zclose = np.full(n, np.nan); yclose = np.full(n, np.nan); y0 = None; hold = np.zeros((n, 3))
STEP = 0.01
import os; OFF = float(os.environ.get('YAW_OFF', '0')); CLOSE = int(os.environ.get('CLOSE', '40')); RAMP = float(os.environ.get('RAMP', '25')); GZ = float(os.environ.get('GZ', '-0.004')); GRIP = float(os.environ.get('GRIP', '0.018')); LIFT = float(os.environ.get('LIFT', '0.3'))
SLOW = 0.3   # carry at 30% of the step limit (about 0.15 m/s) so the object does not slip
GAIN = 0.2  # the commanded pose is an integrator, so a low gain on the measured error avoids chasing the servo lag
def go(ee, tgt, top=1.0): return np.clip(GAIN * (tgt - ee) / STEP, -top, top)
for t in range(steps):
    s = be.state()
    ee = np.stack([be.data(i).site_xpos[site].copy() for i in range(n)])
    cube = s.qpos[:, cq:cq + 3].cpu().numpy(); goal = task.target_pos.cpu().numpy()
    meas = ee
    quat = s.qpos[:, cq + 3:cq + 7].cpu().numpy()
    cyaw = 2 * np.arctan2(quat[:, 3], quat[:, 0])           # object yaw (it lies flat)
    gyaw = np.array([np.arctan2(be.data(i).site_xmat[site][3], be.data(i).site_xmat[site][0]) for i in range(n)])
    yerr = (cyaw - gyaw + OFF + np.pi / 4) % (np.pi / 2) - np.pi / 4   # square object: nearest quarter turn
    cmd = np.zeros((n, 7), np.float32)
    if y0 is None: y0 = yerr.copy(); g0 = gyaw.copy()
    for i in range(n):
        if done[i]: cmd[i, 6] = 1; continue
        p = phase[i]
        if p == 0:   # hover above the object, gripper open
            tgt = cube[i] + [0, 0, 0.10]; cmd[i, :3] = go(ee[i], tgt); cmd[i, 6] = 1
            cmd[i, 5] = np.clip(GAIN * yerr[i] / 0.08, -1, 1)   # turn the fingers square to the object's faces
            if mode == "no_align" or (np.linalg.norm(meas[i] - tgt) < 0.006 and abs(yerr[i]) < 0.05): phase[i] = 1
        elif p == 1: # descend onto it
            tgt = cube[i] + [0, 0, GZ]; cmd[i, :3] = go(ee[i], tgt, 0.5); cmd[i, 6] = 1
            if mode != "no_align": cmd[i, 5] = np.clip(GAIN * yerr[i] / 0.08, -1, 1)
            if np.linalg.norm(meas[i][:2] - tgt[:2]) < 0.005 and abs(meas[i][2] - tgt[2]) < 0.004: phase[i] = 2; timer[i] = 0
        elif p == 2: # close
            timer[i] += 1; cmd[i, 6] = max(-1.0, 1.0 - 2.0 * timer[i] / RAMP)   # close gradually
            if timer[i] > CLOSE: phase[i] = 3; hold[i] = meas[i]; zclose[i] = np.linalg.norm(cube[i][:2] - meas[i][:2]); yclose[i] = yerr[i]
        elif p == 3: # lift
            timer[i] += 1; tgt = np.array([hold[i][0], hold[i][1], 0.25]); cmd[i, :3] = go(ee[i], tgt, min(LIFT, 0.01 * (timer[i] - CLOSE))); cmd[i, 6] = -1   # ease into the lift
            if meas[i][2] > 0.23: phase[i] = 4; zlift[i] = cube[i][2]
        elif p == 4: # carry over the receiving stand
            tgt = np.array([goal[i][0], goal[i][1], 0.25]) + (meas[i] - cube[i]) * [1, 1, 0]   # centre the object, not the tool
            cmd[i, :3] = go(ee[i], tgt, SLOW); cmd[i, 6] = -1
            if np.linalg.norm(meas[i] - tgt) < 0.008: phase[i] = 5; timer[i] = 0
        elif p == 5: # lower onto it
            tgt = goal[i] + [0, 0, 0.005 + GZ]; cmd[i, :3] = go(ee[i], tgt, SLOW); cmd[i, 6] = -1; timer[i] += 1
            if np.linalg.norm(meas[i] - tgt) < 0.012 or timer[i] > 120: phase[i] = 6; timer[i] = 0
        elif p == 6: # release
            cmd[i, 6] = 1; timer[i] += 1
            if timer[i] > 15: phase[i] = 7
        else:        # retreat upward
            cmd[i, :3] = go(ee[i], np.array([ee[i][0], ee[i][1], 0.30])); cmd[i, 6] = 1
    if os.environ.get("TRACE") and phase[0] in (1, 2, 3) and t % 4 == 0:
        d0 = be.data(0); cons = sorted({(m.geom(c.geom1).name or m.body(m.geom_bodyid[c.geom1]).name, m.geom(c.geom2).name or m.body(m.geom_bodyid[c.geom2]).name) for c in d0.contact[:d0.ncon]})
        print(t, "ph", phase[0], "tool", meas[0].round(3), "cube", cube[0].round(3), "fingers", s.qpos[0, task.finger1_q:task.finger1_q + 2].numpy().round(4), "grip cmd", cmd[0, 6].round(2), [c for c in cons if "cube" in c[0] or "cube" in c[1]])
    a = task.heuristic(s, torch.tensor(cmd), fresh); fresh = torch.zeros(n, dtype=torch.bool)
    # The helper only knows open / fully closed. Squeezing the fingers fully shut pops the object out, so
    # command a finger gap instead: GRIP metres per finger (object half-width is 0.02) while gripping.
    gap = np.where(cmd[:, 6] > 0, 0.04, GRIP)
    a[:, 7] = torch.tensor(-1.0 + 2.0 * gap / 0.04, dtype=a.dtype)
    obs, r, term, trunc, info = env.step(a)
    succ = task.episode_success.cpu().numpy() > 0
    for i in range(n):
        if not done[i] and succ[i]: ok[i] = True; t_ok[i] = (t + 1) * 0.02
        if not done[i] and (bool(term[i]) or bool(trunc[i]) or succ[i]): done[i] = True
    if verbose and t % 25 == 0: print(t, 'phase', phase[:4], 'ee', meas[0].round(3), 'fing', s.qpos[0, task.finger1_q].item().__round__(4), 'yerr', yerr[0].round(2), 'cube', cube[0].round(3), 'goal', goal[0].round(3))
    if done.all(): break
if os.environ.get("DIAG"):
    print("cube z at top of lift:", np.round(zlift, 2).tolist()); print("cube-to-tool xy after closing:", np.round(zclose, 3).tolist())
    print("yaw error at start:", np.round(y0, 2).tolist()); print("yaw error after closing:", np.round(yclose, 2).tolist()); print("gripper yaw at start:", np.round(g0, 2).tolist())
    print("final cube - goal:", np.round(cube - goal, 2).tolist()); print("success:", ok.tolist())
print(json.dumps({"mode": mode, "seed": seed, "episodes": n, "success": int(ok.sum()), "median_time_s": None if not ok.any() else float(np.nanmedian(t_ok)), "final_phase_counts": np.bincount(phase, minlength=8).tolist()}))
