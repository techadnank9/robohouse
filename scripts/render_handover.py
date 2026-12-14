"""Render a preview MP4 of the scripted G1 drink hand-over (MuJoCo, G1 with hands, pelvis held).
A red cylinder stands in for the drink: it sits on the marked spot, follows the hand from grasp to release,
then stays at the hand-over point (where the person takes it). Preview only; not physics of the grasp.
Usage: .venv/bin/python scripts/render_handover.py [out.mp4]
"""
from __future__ import annotations

import math
import subprocess
import sys
from pathlib import Path

import mujoco
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from hbench.handover_plan import MODEL, RIGHT_ARM, TOOL, plan  # noqa: E402

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/media/g1_handover_preview.mp4")
W, H, FPS, VMAX = 640, 480, 30, 0.5


def main():
    m = mujoco.MjModel.from_xml_path(str(MODEL))
    d = mujoco.MjData(m)
    mujoco.mj_resetDataKeyframe(m, d, 0)
    mujoco.mj_forward(m, d)
    adr = [m.jnt_qposadr[m.joint(n).id] for n in RIGHT_ARM]
    body = m.body(TOOL[0]).id
    p = plan()
    wp = p["waypoints"]
    drink_start = np.array(p["targets_world"]["grasp"])
    q = np.array([d.qpos[a] for a in adr])
    seq = [("pre_grasp", wp["pre_grasp"]), ("grasp", wp["grasp"]), ("lift", wp["lift"]),
           ("handover", wp["handover"]), ("hold", wp["handover"]), ("retract", wp["retract"]), ("home", list(q))]
    r = mujoco.Renderer(m, H, W)
    cam = mujoco.MjvCamera()
    cam.lookat[:] = [0.25, -0.1, 0.85]
    cam.distance, cam.azimuth, cam.elevation = 1.9, 210, -15
    frames, drink, carried = [], drink_start.copy(), False
    for name, target in seq:
        target = np.array(target)
        steps = int(1.0 * FPS) if name == "hold" else max(1, int(math.ceil(np.max(np.abs(target - q)) / VMAX * FPS)))
        start = q.copy()
        for k in range(1, steps + 1):
            a = k / steps
            s = a * a * (3 - 2 * a)
            q = start + (target - start) * s if name != "hold" else start
            d.qpos[adr] = q
            mujoco.mj_kinematics(m, d)
            tip = d.xpos[body] + d.xmat[body].reshape(3, 3) @ TOOL[1]
            if name in ("lift", "handover", "hold"):
                carried = True
            if name == "retract":
                carried = False
            if carried:
                drink = tip.copy()
            r.update_scene(d, cam)
            g = r.scene.geoms[r.scene.ngeom]
            mujoco.mjv_initGeom(g, mujoco.mjtGeom.mjGEOM_CYLINDER, np.array([0.03, 0.03, 0.08]),
                                drink - np.array([0, 0, 0.0]), np.eye(3).flatten(), np.array([0.85, 0.15, 0.15, 1]))
            r.scene.ngeom += 1
            t = r.scene.geoms[r.scene.ngeom]                     # the table top under the marked spot
            mujoco.mjv_initGeom(t, mujoco.mjtGeom.mjGEOM_BOX, np.array([0.18, 0.18, 0.01]),
                                drink_start - np.array([0, 0, 0.09]), np.eye(3).flatten(), np.array([0.55, 0.42, 0.28, 1]))
            r.scene.ngeom += 1
            frames.append(r.render().tobytes())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                    "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", str(OUT)],
                   input=b"".join(frames), check=True)
    print(f"{OUT} ({len(frames) / FPS:.1f} s)")


if __name__ == "__main__":
    main()
