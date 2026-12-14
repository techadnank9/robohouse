"""Right Dex3 side grasp with pose IK and contact-gated supported release.

Exact simulator state, braced torso, scripted compliant receiving palm. No object
pose writes, attachment constraints, or changes to the robot's physical model.
"""
import numpy as np

ARM = ('shoulder_pitch', 'shoulder_roll', 'shoulder_yaw', 'elbow',
       'wrist_roll', 'wrist_pitch', 'wrist_yaw')
FINGERS = ('thumb_0', 'thumb_1', 'thumb_2', 'index_0', 'index_1', 'middle_0', 'middle_1')
SCALE = 3.2


class SupportGate:
    def __init__(self, steps=10, min_force=2.0):
        self.steps, self.min_force, self.count = steps, min_force, 0

    def update(self, force, upright):
        self.count = self.count + 1 if force >= self.min_force and upright else 0
        return self.count >= self.steps


class G1Dex3Handover:
    phases = ('raise', 'approach', 'grasp', 'lift', 'present', 'support', 'release', 'retract')

    def __init__(self, mujoco, model, mode='full'):
        if mode not in ('full', 'no_finger_close'):
            raise ValueError('expected full or no_finger_close')
        self.mj, self.m, self.mode = mujoco, model, mode
        self.kd = mujoco.MjData(model)
        names = ['right_' + j + '_joint' for j in ARM] + ['right_hand_' + j + '_joint' for j in FINGERS]
        ids = [model.joint(n).id for n in names]
        self.q = model.jnt_qposadr[ids].copy()
        self.v = model.jnt_dofadr[ids[:7]].copy()
        self.lo, self.hi = model.jnt_range[ids].T.copy()
        self.hi[1] = min(self.hi[1], 0.05)  # avoid upper arm/torso collision
        self.home = model.key_ctrl[model.key('stand').id][[model.actuator(n).id for n in names]].copy()
        self.cmd = self.home.copy()
        self.wrist = model.body('right_wrist_yaw_link').id
        self.can = model.body('props/can').id
        self.gc = model.geom('props/can_geom').id
        self.palm = model.geom('props/hand_palm').id
        self.hand = model.body('props/hand').id
        self.mocap = model.body_mocapid[model.body('props/hand_target').id]
        self.offset = np.array([.125, .045, 0.])
        self.rotation = np.eye(3)
        self.open = np.array([0., 0., 0., 0., 0., 0., 0.])
        self.closed = np.array([0., -.5, -1.2, .9, 1.1, .9, 1.1])
        self.phase = self.timer = self.t = 0
        self.support = SupportGate()
        self.support_force = 0.
        self.finger_contacts = set()
        self.anchor = None
        self.target = None

    def contacts(self, d):
        fingers, force = set(), 0.
        for i, c in enumerate(d.contact[:d.ncon]):
            if self.gc not in (c.geom1, c.geom2):
                continue
            other = c.geom2 if c.geom1 == self.gc else c.geom1
            name = self.m.body(self.m.geom_bodyid[other]).name
            if name.startswith('right_hand_'):
                fingers.add(name)
            if other == self.palm:
                wrench = np.zeros(6)
                self.mj.mj_contactForce(self.m, d, i, wrench)
                force += max(0., wrench[0])
        return fingers, force

    def ik(self, d, target):
        self.kd.qpos[:] = d.qpos
        self.kd.qpos[self.q[:7]] = self.cmd[:7]
        self.mj.mj_kinematics(self.m, self.kd)
        self.mj.mj_comPos(self.m, self.kd)
        R = self.kd.xmat[self.wrist].reshape(3, 3)
        p = self.kd.xpos[self.wrist] + R @ self.offset
        jp, jr = np.zeros((3, self.m.nv)), np.zeros((3, self.m.nv))
        self.mj.mj_jac(self.m, self.kd, jp, jr, p, self.wrist)
        dx = target - p
        dx *= min(1., .003 / max(np.linalg.norm(dx), 1e-9))
        dr = .5 * sum((np.cross(R[:, i], self.rotation[:, i]) for i in range(3)))
        dr *= min(1., .025 / max(np.linalg.norm(dr), 1e-9))
        J = np.vstack([jp[:, self.v], .25 * jr[:, self.v]])
        delta = J.T @ np.linalg.solve(J @ J.T + 1e-5 * np.eye(6), np.r_[dx, .25 * dr])
        self.cmd[:7] = np.clip(self.cmd[:7] + np.clip(delta, -.035, .035), self.lo[:7], self.hi[:7])

    def act(self, d, goal):
        can = d.xpos[self.can].copy()
        if self.anchor is None:
            self.anchor = can.copy()
        here = d.xpos[self.wrist] + d.xmat[self.wrist].reshape(3, 3) @ self.offset
        self.finger_contacts, self.support_force = self.contacts(d)
        upright = d.xmat[self.can].reshape(3, 3)[2, 2] > .97
        p = self.phase
        if p == 0:
            target = np.array([.22, -.34, .92])
        elif p == 1:
            target = self.anchor.copy()
        elif p == 2:
            target = self.anchor.copy()
        elif p == 3:
            target = self.anchor.copy(); target[2] = goal[2] + .055
        elif p == 4:
            target = goal.copy(); target[2] += .055
        elif p == 5:
            target = goal.copy(); target[2] += .055 - min(self.timer * .0006, .08)
        elif p == 6:
            target = self.target.copy()
        else:
            target = np.array([.22, -.36, 1.01])
        # Receiver reaches only after the lift, remains under the presentation point.
        receiver = np.array([goal[0] if p >= 4 else .62, goal[1], goal[2] - .061])
        delta = receiver - d.mocap_pos[self.mocap]
        d.mocap_pos[self.mocap] += delta * min(1., .003 / max(np.linalg.norm(delta), 1e-9))
        self.ik(d, target)
        close = p in (2, 3, 4, 5) and self.mode != 'no_finger_close'
        ft = self.closed if close else self.open
        self.cmd[7:] += np.clip(ft - self.cmd[7:], -.025, .025)
        self.target = target.copy()
        self.timer += 1
        err = np.linalg.norm(here - target)
        advance = False
        if p in (0, 1):
            advance = err < .015 and self.timer > 40
        elif p == 2:
            opposing = any('thumb' in n for n in self.finger_contacts) and any('index' in n or 'middle' in n for n in self.finger_contacts)
            advance = self.timer >= 100 and (opposing or self.mode == 'no_finger_close')
        elif p in (3, 4):
            advance = err < .018 and self.timer > 60
        elif p == 5:
            advance = self.support.update(self.support_force, upright)
        elif p == 6:
            advance = self.timer >= 65
        if advance:
            self.phase += 1; self.timer = 0
        self.t += 1
        return ((np.clip(self.cmd, self.lo, self.hi) - self.home) / SCALE).astype(np.float32)
