"""Scripted two-arm can pick-up and handover for the braced Unitree G1 (nist_arena/can_handover_g1).

A waypoint sequence for both wrists (raise, reach either side of the can, close in, squeeze, carry to the
handover point), turned into the task's 14 joint-offset actions by damped least-squares IK on the commanded
arm pose. No learning. Same logic as scripts/g1_scripted_handover.py, one episode at a time, for the shim.
Modes: full (gentle squeeze) | firm_squeeze | no_raise (skips the raise step: arms go into the table)."""
import numpy as np

JOINTS = ("shoulder_pitch", "shoulder_roll", "shoulder_yaw", "elbow", "wrist_roll", "wrist_pitch", "wrist_yaw")
MODES = ("full", "firm_squeeze", "no_raise", "one_hand", "to_palm", "give", "give_no_raise", "give_no_level", "give_no_clamp")
OFF = np.array([0.02, 0.0, 0.0])   # centre of the wrist link's collision box (the hand shell does not collide)
WIDE, STEP, LIFT_STEP, FWD, GRIP_HEIGHT, HOLD, SCALE = 0.17, 0.012, 0.004, 0.015, 0.04, 15, 0.8


class G1CanHandover:
    def __init__(self, mujoco, model, mode="full"):
        if mode not in MODES:
            raise ValueError(f"script_mode {mode!r}: expected one of {MODES}")
        self.mj, self.m, self.mode = mujoco, model, mode
        self.squeeze = 0.02 if mode == "firm_squeeze" else 0.05   # commanded wrist distance from the can axis
        self.kd = mujoco.MjData(model)
        self.arms = []
        for side in ("left", "right"):
            ids = [model.joint(f"{side}_{j}_joint").id for j in JOINTS]
            self.arms.append(dict(side=side, sign=1.0 if side == "left" else -1.0,
                                  q=np.array([model.jnt_qposadr[j] for j in ids]),
                                  v=np.array([model.jnt_dofadr[j] for j in ids]),
                                  lo=model.jnt_range[ids, 0].copy(), hi=model.jnt_range[ids, 1].copy(),
                                  body=model.body(f"{side}_wrist_yaw_link").id))
        key = model.key_qpos[model.key("stand").id]
        for a in self.arms:
            a["home"] = key[a["q"]].copy()
            a["cmd"] = a["home"].copy()
        names = [model.body(i).name for i in range(model.nbody)]
        self.can = model.body("props/cup" if "props/cup" in names else "props/can").id   # mug or can
        self.phase = self.timer = self.held = self.t = 0
        self.palm = None
        if mode == "to_palm":   # a fixed plate standing in for a person's open hand: set the object on it and let go
            g = model.geom("props/palm_geom")
            self.palm_geom = g.id
            self.palm = np.array([model.geom_pos[g.id][0], model.geom_pos[g.id][1], model.geom_pos[g.id][2] + model.geom_size[g.id][2]])
            self.half_h = float(model.geom_size[model.geom("props/can_geom").id][1])
            self.low = 0.0
        self.bias = np.zeros(3)

    def _point(self, qpos, a):
        mj, kd = self.mj, self.kd
        kd.qpos[:] = qpos
        mj.mj_kinematics(self.m, kd)
        mj.mj_comPos(self.m, kd)
        p = kd.xpos[a["body"]] + kd.xmat[a["body"]].reshape(3, 3) @ OFF
        jac = np.zeros((3, self.m.nv))
        mj.mj_jac(self.m, kd, jac, None, p, a["body"])
        return p.copy(), jac[:, a["v"]]

    # ---- "give": hand a drink can to a person's hand that moves and bears the can's weight -------------------------
    HAND_AWAY, HAND_RECV, HAND_SPEED = 0.56, 0.33, 0.005   # hand x when away / receiving (m); m per control step

    def _give_setup(self):
        m = self.m
        g = m.geom("props/can_geom").id
        self.g_can, self.rad, self.half_h = g, float(m.geom_size[g][0]), float(m.geom_size[g][1])
        self.sq, self.gh = self.rad, max(0.015, self.half_h - 0.04)   # commanded wrist distance from the can axis; grip height
        self.fwd = 0.008    # wrists this far ahead of the can centre
        self.yaw_w = 0.4    # weight of the wrist-orientation task against position
        self.toe = 0.3      # rad each wrist is turned inward, so the can is cradled against the forearms
        self.hand = m.body("props/hand").id
        self.mocap = int(m.body_mocapid[m.body("props/hand_target").id])
        self.hand_geoms = {i for i in range(m.ngeom) if int(m.geom_bodyid[i]) == self.hand}
        self.hand_z = float(m.body_pos[m.body("props/hand_target").id][2])   # top of the palm
        self.hx, self.hz, self.bz, self.low, self.x0 = self.HAND_AWAY, self.hand_z, 0.0, 0.0, None
        # the upper arms press into the torso if the shoulders roll inward much: keep roll near home, so the IK
        # brings the wrists together with shoulder yaw and the elbows instead
        self.glo, self.ghi = [], []
        for arm in self.arms:
            lo, hi = arm["lo"].copy(), arm["hi"].copy()
            if arm["sign"] > 0:
                lo[1] = max(lo[1], arm["home"][1] - 0.15)
            else:
                hi[1] = min(hi[1], arm["home"][1] + 0.15)
            if self.mode == "give_no_clamp":   # ablation: let the shoulders roll into the torso
                lo, hi = arm["lo"].copy(), arm["hi"].copy()
            self.glo.append(lo); self.ghi.append(hi)
        if self.mode == "give_no_level":       # ablation: no wrist-orientation control
            self.yaw_w = 0.0

    def _point_yaw(self, qpos, a):
        """Control point, its position Jacobian, the wrist's pointing error (tilt, heading) and that error's Jacobian."""
        mj, kd = self.mj, self.kd
        kd.qpos[:] = qpos
        mj.mj_kinematics(self.m, kd)
        mj.mj_comPos(self.m, kd)
        R = kd.xmat[a["body"]].reshape(3, 3)
        p = kd.xpos[a["body"]] + R @ OFF
        jp, jr = np.zeros((3, self.m.nv)), np.zeros((3, self.m.nv))
        mj.mj_jac(self.m, kd, jp, jr, p, a["body"])
        # small rotation that would bring the wrist's axes onto the world's (level, straight ahead, inner face upright)
        t = -a["sign"] * self.toe   # toe-in: each wrist turned inward about the vertical
        e = 0.5 * (np.cross(R[:, 0], [np.cos(t), np.sin(t), 0]) + np.cross(R[:, 1], [-np.sin(t), np.cos(t), 0]) + np.cross(R[:, 2], [0, 0, 1]))
        return p.copy(), jp[:, a["v"]], e, jr[:, a["v"]]

    def act_give(self, d, goal):
        m = self.m
        if not hasattr(self, "hand"):
            self._give_setup()
        can = d.xpos[self.can].copy()
        meas = [d.xpos[a["body"]] + d.xmat[a["body"]].reshape(3, 3) @ OFF for a in self.arms]
        touching, on_hand = set(), False
        for c in d.contact[:d.ncon]:
            g1, g2 = int(c.geom1), int(c.geom2)
            if self.g_can in (g1, g2):
                other = g2 if g1 == self.g_can else g1
                on_hand |= other in self.hand_geoms
                touching.add(m.body(int(m.geom_bodyid[other])).name)
        both = any(b.startswith("left_") for b in touching) and any(b.startswith("right_") for b in touching)
        if self.mode == "give_no_raise" and self.phase == 0:
            self.phase = 2
        p, step = self.phase, STEP
        carry_z = self.hand_z + self.half_h + 0.03          # can centre height while it is carried over the hand
        # the person: reach in once the can is up, wait, then withdraw with it once the robot has let go
        want_x = self.HAND_RECV if 4 <= p <= 8 and (p > 4 or can[2] > self.hand_z + self.half_h + 0.012) else self.HAND_AWAY
        want_z = self.hand_z
        if p >= 9:
            want_x, want_z = self.HAND_AWAY, self.hand_z + 0.03
        self.hx += float(np.clip(want_x - self.hx, -self.HAND_SPEED, self.HAND_SPEED))
        self.hz += float(np.clip(want_z - self.hz, -0.002, 0.002))
        d.mocap_pos[self.mocap] = [self.hx, 0.0, self.hz]
        hand_here = d.xpos[self.hand]
        targets = []
        for a, here in zip(self.arms, meas):
            sg = a["sign"]
            if p == 0:
                tg = np.array([here[0] if self.t == 0 else 0.02, sg * 0.24, 0.90])
            elif p == 1:
                tg = np.array([can[0], sg * WIDE, 0.90])
            elif p == 2:
                tg = np.array([can[0] + self.fwd, sg * WIDE, can[2] + self.gh])
            elif p == 3:
                tg = np.array([can[0] + self.fwd, can[1] + sg * self.sq, can[2] + self.gh])
            elif p == 4:    # straight up
                tg, step = np.array([self.x0 + self.fwd, sg * self.sq, carry_z + self.gh + self.bz]), LIFT_STEP
            elif p == 5:    # forward over the hand
                tg, step = np.array([self.HAND_RECV + self.fwd, sg * self.sq, carry_z + self.gh + self.bz]), LIFT_STEP
            elif p == 6:    # down onto the hand
                tg, step = np.array([self.HAND_RECV + self.fwd, sg * self.sq, carry_z + self.gh + self.bz - self.low]), LIFT_STEP
            elif p == 7:    # let go
                tg = np.array([here[0], sg * WIDE, here[2]])
            else:           # draw the arms back
                tg = np.array([0.12, sg * 0.24, 0.95])
            targets.append(tg)
        err = max(float(np.linalg.norm(h - t)) for h, t in zip(meas, targets))
        self.timer += 1
        if p in (0, 1) and (err < 0.04 or self.timer > 60):
            self.phase, self.timer = p + 1, 0
        elif p == 2 and (err < 0.03 or self.timer > 60):
            self.phase, self.timer = 3, 0
        elif p == 3:
            self.held = self.held + 1 if both else 0
            if self.held >= HOLD or self.timer > 150:
                self.phase, self.timer, self.x0 = 4, 0, float(can[0])
        elif p == 4:
            if (can[2] > carry_z - 0.012 and abs(float(hand_here[0]) - self.HAND_RECV) < 0.015) or self.timer > 250:
                self.phase, self.timer = 5, 0
        elif p == 5:
            if abs(float(can[0] - hand_here[0])) < 0.012 or self.timer > 150:
                self.phase, self.timer = 6, 0
        elif p == 6:
            self.low = min(self.low + 0.0015, 0.10)
            if on_hand or self.timer > 120:
                self.phase, self.timer = 7, 0
        elif p == 7 and self.timer > 35:
            self.phase, self.timer = 8, 0
        elif p == 8 and self.timer > 25:
            self.phase, self.timer = 9, 0
        qpos = d.qpos.copy()
        for a in self.arms:
            qpos[a["q"]] = a["cmd"]
        action = np.zeros(14, dtype=np.float32)
        sag = 0.0
        for k, (a, tg) in enumerate(zip(self.arms, targets)):
            pc, jac, yaw, jyaw = self._point_yaw(qpos, a)
            sag += 0.5 * float(pc[2] - meas[k][2])
            dx = tg - pc
            n = float(np.linalg.norm(dx))
            if n > step:
                dx *= step / n
            if 1 <= p <= 7:   # keep the wrists level and pointing straight ahead, so their inner faces stay parallel and upright
                jac = np.vstack([jac, self.yaw_w * jyaw])
                dx = np.concatenate([dx, self.yaw_w * np.clip(yaw, -0.06, 0.06)])
            lo, hi = self.glo[k], self.ghi[k]
            for _ in range(3):   # drop joints that are at a bound and being pushed further into it, then solve again
                dq = jac.T @ np.linalg.solve(jac @ jac.T + 1e-3 * np.eye(jac.shape[0]), dx)
                stuck = ((a["cmd"] <= lo + 1e-6) & (dq < 0)) | ((a["cmd"] >= hi - 1e-6) & (dq > 0))
                if not stuck.any():
                    break
                jac = jac.copy(); jac[:, stuck] = 0.0
            a["cmd"] = np.clip(a["cmd"] + dq, lo, hi)
            action[7 * k:7 * k + 7] = (a["cmd"] - a["home"]) / SCALE
        if 4 <= p <= 6:   # the arms sag under the can: command higher by the measured sag (smoothed)
            self.bz = float(np.clip(self.bz + 0.08 * (sag - self.bz), 0.0, 0.12))
        self.t += 1
        return np.clip(action, -1.5, 1.5)

    def act_one_hand(self, d, goal):
        """Right wrist only: go beside the mug at hook height, slide under the overhead bar, lift to the goal."""
        can = d.xpos[self.can].copy(); goal = np.asarray(goal, dtype=float)
        a = self.arms[1]
        here = d.xpos[a["body"]] + d.xmat[a["body"]].reshape(3, 3) @ OFF
        p, step = self.phase, STEP
        if p == 0:
            tg = np.array([can[0] + 0.005, can[1] - 0.17, can[2] + 0.15])
        elif p == 1:
            tg = np.array([can[0] + 0.005, can[1], can[2] + 0.15])
        else:
            tg, step = np.array([goal[0] + 0.005, goal[1], goal[2] + 0.20]), LIFT_STEP
        self.timer += 1
        if p < 2 and (float(np.linalg.norm(here - tg)) < 0.02 or self.timer > 100):
            self.phase, self.timer = p + 1, 0
        qpos = d.qpos.copy(); qpos[a["q"]] = a["cmd"]
        pc, jac = self._point(qpos, a)
        if float(np.linalg.norm(tg + self.bias - pc)) < 2 * step:   # the arm sags under position control: integrate the error
            self.bias = np.clip(self.bias + 0.1 * (tg - here), -0.1, 0.1)
        dx = tg + self.bias - pc; n = float(np.linalg.norm(dx))
        if n > step:
            dx *= step / n
        a["cmd"] = np.clip(a["cmd"] + jac.T @ np.linalg.solve(jac @ jac.T + 1e-3 * np.eye(3), dx), a["lo"], a["hi"])
        action = np.zeros(14, dtype=np.float32)
        action[7:] = (a["cmd"] - a["home"]) / SCALE
        return np.clip(action, -1.5, 1.5)

    def act(self, d, goal):
        if self.mode == "one_hand":
            return self.act_one_hand(d, goal)
        if self.mode.startswith("give"):
            return self.act_give(d, goal)
        """d: the env's MjData; goal: handover point (3,). Returns the 14 actions (left arm, then right)."""
        m = self.m
        can = d.xpos[self.can].copy()
        goal = np.asarray(goal, dtype=float)
        meas = [d.xpos[a["body"]] + d.xmat[a["body"]].reshape(3, 3) @ OFF for a in self.arms]
        if self.mode == "no_raise" and self.phase == 0:
            self.phase = 2
        p, step, targets = self.phase, STEP, []
        for a, here in zip(self.arms, meas):
            sg = a["sign"]
            if p == 0:      # raise clear of the table
                tg = np.array([here[0] if self.t == 0 else 0.02, sg * 0.24, 0.90])
            elif p == 1:    # forward, wide
                tg = np.array([can[0], sg * WIDE, 0.90])
            elif p == 2:    # down beside the can
                tg = np.array([can[0] + FWD, sg * WIDE, can[2] + GRIP_HEIGHT])
            elif p == 3:    # close in and squeeze
                tg = np.array([can[0] + FWD, can[1] + sg * self.squeeze, can[2] + GRIP_HEIGHT])
            elif self.palm is not None and p == 4:    # carry to just above the palm
                high = can[2] > self.palm[2] + self.half_h + 0.008   # straight up first, forward only once clear of the palm
                self.cx = self.palm[0] if high else getattr(self, "cx", can[0])
                tg = np.array([self.cx + FWD, self.palm[1] + sg * self.squeeze, self.palm[2] + self.half_h + 0.03 + GRIP_HEIGHT + 0.03])   # +0.03: the arms sag under load
                step = LIFT_STEP
            elif self.palm is not None and p == 5:    # lower until the object touches the palm
                tg = np.array([self.palm[0] + FWD, self.palm[1] + sg * self.squeeze, self.palm[2] + self.half_h + 0.03 + GRIP_HEIGHT - self.low])
                step = LIFT_STEP
            elif self.palm is not None and p == 6:    # let go: wrists apart
                tg = np.array([here[0], self.palm[1] + sg * WIDE, here[2]])
            elif self.palm is not None and p >= 7:    # draw the arms back
                tg = np.array([0.12, sg * 0.24, here[2] if self.timer < 5 else 1.0])
            else:           # carry to the handover point
                tg = np.array([goal[0] + FWD, goal[1] + sg * self.squeeze, goal[2] + GRIP_HEIGHT])
                step = LIFT_STEP
            targets.append(tg)
        err = max(float(np.linalg.norm(h - t)) for h, t in zip(meas, targets))
        self.timer += 1
        if p in (0, 1) and (err < 0.04 or self.timer > 60):
            self.phase, self.timer = p + 1, 0
        elif p == 2 and (err < 0.03 or self.timer > 60):
            self.phase, self.timer = 3, 0
        elif p == 3:
            touching = set()
            for c in d.contact[:d.ncon]:
                b1, b2 = int(m.geom_bodyid[c.geom1]), int(m.geom_bodyid[c.geom2])
                if self.can in (b1, b2):
                    touching.add(m.body(b2 if b1 == self.can else b1).name)
            both = any(b.startswith("left_") for b in touching) and any(b.startswith("right_") for b in touching)
            self.held = self.held + 1 if both else 0
            if self.held >= HOLD or self.timer > 150:
                self.phase, self.timer = 4, 0
        if self.palm is not None and self.phase >= 4:
            on = any({int(c.geom1), int(c.geom2)} == {self.palm_geom, int(m.geom("props/can_geom").id)} for c in d.contact[:d.ncon])
            off = float(np.linalg.norm(can[:2] - self.palm[:2]))
            if self.phase == 4 and ((off < 0.02 and err < 0.05) or self.timer > 220):
                self.phase, self.timer = 5, 0
            elif self.phase == 5:
                self.low = min(self.low + 0.0015, 0.09)
                if on or self.timer > 120:
                    self.phase, self.timer = 6, 0
            elif self.phase == 6 and self.timer > 35:
                self.phase, self.timer = 7, 0
        qpos = d.qpos.copy()
        for a in self.arms:
            qpos[a["q"]] = a["cmd"]
        action = np.zeros(14, dtype=np.float32)
        for k, (a, tg) in enumerate(zip(self.arms, targets)):
            pc, jac = self._point(qpos, a)
            dx = tg - pc
            n = float(np.linalg.norm(dx))
            if n > step:
                dx *= step / n
            a["cmd"] = np.clip(a["cmd"] + jac.T @ np.linalg.solve(jac @ jac.T + 1e-3 * np.eye(3), dx), a["lo"], a["hi"])
            action[7 * k:7 * k + 7] = (a["cmd"] - a["home"]) / SCALE
        self.t += 1
        return np.clip(action, -1.5, 1.5)
