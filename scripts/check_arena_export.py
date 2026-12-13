"""Sanity-check Kinema task exports (official nist_arena/ or the stand-in) before anyone trains on them.

Run with the Kinema venv (MuJoCo 3.16):
  third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/check_arena_export.py nist_arena_standin
For each <dir>/<task>/task.yaml:
  1. compiles through Kinema (taskdef) and composes robot + props;
  2. robot at the home keyframe is not already touching the props;
  3. success is NOT already true at rest (else every trial passes trivially);
  4. sweeping each prop joint through its range CAN make the success quantity drop below threshold;
  5. the manipulated point is within reach of the fingertip at home (< 0.45 m).
Supports the common form  success: {when: "<quantity> < <x>"}  with a distance quantity.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

import mujoco
import numpy as np
import yaml


def ref_point(m, d, text: str, goals: dict) -> np.ndarray:
    kind, _, rest = text.partition(":")
    if kind == "goal":
        return np.array(goals[rest]["center"], dtype=float)
    name, _, off = rest.partition("@")
    b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, name)
    o = np.array([float(x) for x in off.split(",")]) if off else np.zeros(3)
    return d.xpos[b] + d.xmat[b].reshape(3, 3) @ o


def check(task_yaml: Path, kinema_py: str) -> dict:
    spec = yaml.safe_load(task_yaml.read_text())
    out = {"task": task_yaml.parent.name, "ok": True, "issues": []}
    info = subprocess.run([kinema_py, "-m", "taskdef", "inspect", "--task-spec", str(task_yaml)],
                          capture_output=True, text=True)
    if info.returncode != 0:
        return {**out, "ok": False, "issues": ["taskdef inspect failed: " + info.stderr.strip()[-300:]]}
    mjcf = json.loads(info.stdout)["mjcf"]
    m = mujoco.MjModel.from_xml_path(mjcf)
    d = mujoco.MjData(m)
    key = (spec.get("reset") or {}).get("key", "home")
    mujoco.mj_resetDataKeyframe(m, d, mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_KEY, key))
    mujoco.mj_forward(m, d)
    goals = {g["name"]: g for g in spec.get("goals", [])}
    qs = spec.get("quantities", {})
    succ = spec.get("success", {})
    mt = re.fullmatch(r"\s*(\w+)\s*<\s*([0-9.]+)\s*", str(succ.get("when", "")))
    if not mt or "distance" not in qs.get(mt.group(1), {}):
        out["issues"].append(f"success form not checked automatically: {succ}")
        return out
    qname, thr = mt.group(1), float(mt.group(2))
    a, b = qs[qname]["distance"]

    def dist():
        mujoco.mj_kinematics(m, d)
        return float(np.linalg.norm(ref_point(m, d, a, goals) - ref_point(m, d, b, goals)))

    # 2. contacts between robot and props at home
    mujoco.mj_forward(m, d)
    props_bodies = {i for i in range(m.nbody) if m.body(i).name.startswith("props/")}
    touching = [(m.geom(c.geom1).name, m.geom(c.geom2).name) for c in d.contact[:d.ncon]
                if (m.geom_bodyid[c.geom1] in props_bodies) != (m.geom_bodyid[c.geom2] in props_bodies)
                and min(m.geom_bodyid[c.geom1], m.geom_bodyid[c.geom2]) > 0]
    if touching:
        out["ok"] = False
        out["issues"].append(f"robot touches props at home: {touching[:3]}")
    # 3. trivially true at rest?
    rest = dist()
    out["rest_distance_m"] = round(rest, 4)
    if rest < thr:
        out["ok"] = False
        out["issues"].append(f"success already true at rest ({rest:.3f} < {thr})")
    # 4. sweep prop joints
    best, best_q = rest, None
    q0 = d.qpos.copy()
    for j in range(m.njnt):
        if not m.joint(j).name.startswith("props/") or m.jnt_type[j] not in (2, 3):  # slide, hinge
            continue
        lo, hi = m.jnt_range[j] if m.jnt_limited[j] else (-np.pi, np.pi)
        adr = m.jnt_qposadr[j]
        for v in np.linspace(lo, hi, 200):
            d.qpos[:] = q0
            d.qpos[adr] = v
            dv = dist()
            if dv < best:
                best, best_q = dv, (m.joint(j).name, round(float(v), 4))
    d.qpos[:] = q0
    out["best_distance_m"], out["best_joint_value"] = round(best, 4), best_q
    if best >= thr:
        out["ok"] = False
        out["issues"].append(f"no prop joint value reaches success (best {best:.3f} >= {thr})")
    # 5. reach
    tip = ref_point(m, d, "body:hand@0,0,0.1034", goals)
    handle = ref_point(m, d, a if not a.startswith("goal:") else b, goals)
    out["tip_to_handle_m"] = round(float(np.linalg.norm(tip - handle)), 4)
    if out["tip_to_handle_m"] > 0.45:
        out["issues"].append("manipulated point is far from the fingertip at home (> 0.45 m)")
    return out


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "nist_arena_standin")
    kpy = sys.executable
    results = [check(t, kpy) for t in sorted(root.glob("*/task.yaml"))]
    for r in results:
        mark = "OK  " if r["ok"] else "FAIL"
        print(f"{mark} {r['task']:<14} rest={r.get('rest_distance_m')}  best={r.get('best_distance_m')} "
              f"at {r.get('best_joint_value')}  tip->handle={r.get('tip_to_handle_m')}  {'; '.join(r['issues'])}")
    return 0 if all(r["ok"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
