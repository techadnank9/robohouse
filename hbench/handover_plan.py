"""Plan the right-arm joint waypoints for a scripted drink handover on the Unitree G1 (with hands).

Inverse kinematics on mujoco_menagerie's G1-with-hands model with the pelvis fixed (on the real robot Unitree's
stock controller keeps the robot standing; we only move the arm through rt/arm_sdk). Targets are in the
pelvis frame of a standing G1, in metres: x forward, y left, z up.

The same waypoints drive the MuJoCo preview and the real robot, so the operator places the drink at the
marked spot relative to the robot's feet (docs/G1_HANDOVER.md).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
MODEL = REPO / "third_party/mujoco_menagerie/unitree_g1/scene_with_hands.xml"
RIGHT_ARM = ["right_shoulder_pitch_joint", "right_shoulder_roll_joint", "right_shoulder_yaw_joint",
             "right_elbow_joint", "right_wrist_roll_joint", "right_wrist_pitch_joint", "right_wrist_yaw_joint"]
RIGHT_ARM_MOTORS = [22, 23, 24, 25, 26, 27, 28]       # Unitree G1 29-DoF motor indices (arm_sdk)
TOOL = ("right_wrist_yaw_link", np.array([0.10, 0.0, 0.0]))   # point between the fingers


@dataclass
class HandoverSpec:
    drink_xyz: tuple = (0.32, -0.20, -0.02)     # grasp point, pelvis frame (drink on a table ~0.72 m high)
    approach_back_m: float = 0.10               # pre-grasp: this far behind the drink
    lift_m: float = 0.10
    handover_xyz: tuple = (0.42, -0.08, 0.20)   # hand-over point, pelvis frame (about chest height)
    waypoints: list = field(default_factory=lambda: ["pre_grasp", "grasp", "lift", "handover", "retract"])


def _model():
    import mujoco
    m = mujoco.MjModel.from_xml_path(str(MODEL))
    d = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, d, 0)
    mujoco.mj_forward(m, d)
    return mujoco, m, d


def solve_ik(target_world, q0, mujoco, m, d, iters=300, damping=0.05):
    jids = [m.joint(n).id for n in RIGHT_ARM]
    qadr = [m.jnt_qposadr[j] for j in jids]
    dadr = [m.jnt_dofadr[j] for j in jids]
    lo = np.array([m.jnt_range[j][0] for j in jids])
    hi = np.array([m.jnt_range[j][1] for j in jids])
    body = m.body(TOOL[0]).id
    q = np.array(q0, float)
    jacp = np.zeros((3, m.nv))
    for _ in range(iters):
        d.qpos[qadr] = q
        mujoco.mj_kinematics(m, d)
        mujoco.mj_comPos(m, d)
        p = d.xpos[body] + d.xmat[body].reshape(3, 3) @ TOOL[1]
        err = np.asarray(target_world) - p
        if np.linalg.norm(err) < 1e-3:
            break
        mujoco.mj_jac(m, d, jacp, None, p, body)
        J = jacp[:, dadr]
        dq = J.T @ np.linalg.solve(J @ J.T + damping ** 2 * np.eye(3), err)
        q = np.clip(q + 0.5 * dq, lo, hi)
    return q, float(np.linalg.norm(err))


def _in_subtree(m, b, root):
    while b > 0:
        if b == root:
            return True
        b = m.body_parentid[b]
    return False


def plan(spec: HandoverSpec | None = None) -> dict:
    """Return {'joints': motor indices, 'waypoints': {name: [7 angles]}, 'errors_m': {...}, 'collisions': {...}}."""
    spec = spec or HandoverSpec()
    mujoco, m, d = _model()
    pelvis = d.xpos[m.body("pelvis").id].copy()
    drink = pelvis + np.array(spec.drink_xyz)
    targets = {
        "pre_grasp": drink - np.array([spec.approach_back_m, 0, 0]),
        "grasp": drink,
        "lift": drink + np.array([0, 0, spec.lift_m]),
        "handover": pelvis + np.array(spec.handover_xyz),
        "retract": pelvis + np.array([0.20, -0.22, 0.05]),
    }
    q = np.zeros(7)
    q[3] = 0.8   # start with a bent elbow (away from the singular straight arm)
    out, errs, coll = {}, {}, {}
    for name in spec.waypoints:
        q, e = solve_ik(targets[name], q, mujoco, m, d)
        out[name] = [round(float(v), 4) for v in q]
        errs[name] = round(e, 4)
        mujoco.mj_forward(m, d)
        root = m.body("right_shoulder_pitch_link").id   # the arm = this body's whole subtree (incl. hand)
        arm_bodies = {b for b in range(m.nbody) if _in_subtree(m, b, root)}
        hits = []
        for c in d.contact[:d.ncon]:
            b1, b2 = m.geom_bodyid[c.geom1], m.geom_bodyid[c.geom2]
            if (b1 in arm_bodies) != (b2 in arm_bodies) and min(b1, b2) > 0:
                hits.append((m.body(b1).name, m.body(b2).name))
        coll[name] = hits[:3]
    return {"joints": RIGHT_ARM_MOTORS, "joint_names": RIGHT_ARM, "waypoints": out, "errors_m": errs,
            "collisions": coll, "targets_world": {k: [round(float(x), 3) for x in v] for k, v in targets.items()}}


if __name__ == "__main__":
    import json
    print(json.dumps(plan(), indent=1))
