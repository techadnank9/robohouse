"""Generate the MuJoCo NIST-arena STAND-IN in Kinema's Unity-export layout (nist_arena_standin/<task>/).

NOT the official NIST arena (that is a Unity scene from the Ultimate Bots team, exported by Kaushik into
nist_arena/). This stand-in uses the exact same file contract (props.xml + task.yaml per task, robot panda,
geometric success predicate) so policies, suites and hbench runs can be built before the real export lands.
All dimensions and thresholds here are ours (provisional). Run: .venv/bin/python scripts/make_nist_standin.py
"""
from __future__ import annotations

import math
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "nist_arena_standin"
TIP = "body:hand@0,0,0.1034"   # Panda fingertip point (same reference Kinema's own examples use)
ACTION = ('{kind: position_offset, actuators: ["actuator1", "actuator2", "actuator3", "actuator4", '
          '"actuator5", "actuator6", "actuator7"], scale: 0.5, key: "home"}')
WOOD = 'rgba="0.55 0.42 0.28 1"'
DARK = 'rgba="0.25 0.25 0.28 1"'


def r3(v):
    return "[" + ", ".join(f"{x:.4f}" for x in v) + "]"


def task_yaml(name: str, title: str, handle: str, goal: tuple, episode_s: float, note: str) -> str:
    return f"""# hbench NIST-arena STAND-IN ({title}); NOT the official arena. Same contract as a Kinema Unity export.
# {note}
kinema_task: 1
name: "standin_{name}"
robot: "panda"
props: .
control_dt: 0.02
episode_seconds: {episode_s}
action: {ACTION}
reset: {{key: "home", joint_noise: 0.1}}
goals:
  - {{name: "open", center: {r3(goal)}, half_extents: [0, 0, 0], marker: 0.02, marker_rgba: [0.2, 0.9, 0.3, 1]}}
viewer: {{eye: [1.6, -1.0, 1.0], target: [0.6, 0, 0.35], fovy_deg: 40}}
quantities:
  reach: {{distance: ["{TIP}", "{handle}"]}}
  open: {{distance: ["{handle}", "goal:open"]}}
observations:
  - joint_pos
  - joint_vel
  - last_action
  - {{rel: ["{handle}", "{TIP}"]}}
  - {{rel: ["goal:open", "{handle}"]}}
rewards:
  - {{expr: "1 - tanh(10 * reach)", weight: 1}}
  - {{potential: "1 - tanh(5 * open)", weight: 10, gamma: 0.98}}
  - {{success: 10}}
  - {{action_rate: 0.01}}
success: {{when: "open < 0.03", hold_steps: 10, terminate: true}}
"""


def write(name: str, props: str, task: str) -> None:
    d = OUT / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "props.xml").write_text(props)
    (d / "task.yaml").write_text(task)


def main() -> None:
    # 1. drawer: slide joint along x; pull the U-handle 0.15 m toward the robot (needs hooking the handle)
    hx, hz = 0.66, 0.30
    write("drawer", f"""<!-- hbench NIST-arena stand-in: drawer (NOT the official arena) -->
<mujoco>
  <worldbody>
    <geom name="carcass_top" type="box" size="0.14 0.17 0.01" pos="0.84 0 {hz+0.07}" {WOOD}/>
    <geom name="carcass_bottom" type="box" size="0.14 0.17 0.01" pos="0.84 0 {hz-0.07}" {WOOD}/>
    <geom name="carcass_back" type="box" size="0.01 0.17 0.08" pos="0.99 0 {hz}" {WOOD}/>
    <body name="drawer" pos="0.80 0 {hz}">
      <joint name="drawer_slide" type="slide" axis="-1 0 0" range="0 0.18" damping="4" armature="0.01"/>
      <geom name="drawer_box" type="box" size="0.10 0.15 0.05" mass="0.6" rgba="0.62 0.5 0.34 1"/>
      <geom name="drawer_front" type="box" size="0.01 0.16 0.06" pos="-0.11 0 0" mass="0.2" {WOOD}/>
      <geom name="handle_post_l" type="capsule" fromto="-0.12 0.06 0 -0.15 0.06 0" size="0.007" mass="0.02" {DARK}/>
      <geom name="handle_post_r" type="capsule" fromto="-0.12 -0.06 0 -0.15 -0.06 0" size="0.007" mass="0.02" {DARK}/>
      <geom name="handle_bar" type="capsule" fromto="-0.15 0.065 0 -0.15 -0.065 0" size="0.008" mass="0.02" {DARK}/>
    </body>
  </worldbody>
</mujoco>
""", task_yaml("drawer", "drawer", "body:props/drawer@-0.15,0,0", (hx - 0.15, 0.0, hz), 5,
                "Success: handle bar centre within 3 cm of its 15 cm-open position, held 10 steps."))

    # 2. lever latch: hinge about y with a return spring; push the lever tip down 40 deg
    px, pz, L, a = 0.66, 0.40, 0.13, math.radians(55)
    write("lever_latch", f"""<!-- hbench NIST-arena stand-in: lever latch (NOT the official arena) -->
<mujoco>
  <worldbody>
    <geom name="latch_plate" type="box" size="0.01 0.06 0.08" pos="{px+0.02:.3f} 0 {pz}" {WOOD}/>
    <body name="lever" pos="{px} 0 {pz}">
      <joint name="lever_hinge" type="hinge" axis="0 -1 0" range="0 60" stiffness="0.4" springref="0" damping="0.05"/>
      <geom name="lever_arm" type="capsule" fromto="0 0 0 {-L} 0 0" size="0.012" mass="0.1" {DARK}/>
      <geom name="lever_knob" type="sphere" pos="{-L} 0 0" size="0.02" mass="0.02" {DARK}/>
    </body>
  </worldbody>
</mujoco>
""", task_yaml("lever_latch", "lever latch", f"body:props/lever@{-L},0,0",
                (px - L * math.cos(a), 0.0, pz - L * math.sin(a)), 4,
                "Success: lever tip within 3 cm of its 55 deg-down position, held 10 steps (spring returns it)."))

    # 3. cabinet door: vertical hinge, push the free edge open (away from robot) 45 deg
    cx, cy, cz, W, b = 0.55, 0.12, 0.275, 0.24, math.radians(45)
    write("cabinet", f"""<!-- hbench NIST-arena stand-in: cabinet door (NOT the official arena) -->
<mujoco>
  <worldbody>
    <geom name="cabinet_side" type="box" size="0.12 0.01 0.13" pos="{cx+0.12:.3f} {cy+0.01:.3f} {cz}" {WOOD}/>
    <body name="cabinet_door" pos="{cx} {cy} {cz}">
      <joint name="cabinet_hinge" type="hinge" axis="0 0 1" range="0 92" damping="0.2"/>
      <geom name="cabinet_panel" type="box" size="0.01 {W/2} 0.12" pos="0 {-W/2} 0" mass="0.4" {WOOD}/>
    </body>
  </worldbody>
</mujoco>
""", task_yaml("cabinet", "cabinet door", f"body:props/cabinet_door@0,{-W},0",
                (cx + W * math.sin(b), cy - W * math.cos(b), cz), 4,
                "Success: door free edge within 3 cm of its 45 deg-open position, held 10 steps."))

    # 4. door: taller, heavier, with a closing spring; push open 45 deg and hold it there
    dx, dy, dz, W2, c = 0.60, 0.11, 0.24, 0.22, math.radians(60)
    write("door", f"""<!-- hbench NIST-arena stand-in: spring-closing door (NOT the official arena) -->
<mujoco>
  <worldbody>
    <geom name="door_jamb" type="box" size="0.02 0.01 0.23" pos="{dx} {dy+0.012:.3f} {dz}" {WOOD}/>
    <body name="door" pos="{dx} {dy} {dz}">
      <joint name="door_hinge" type="hinge" axis="0 0 1" range="0 92" stiffness="1.5" springref="0" damping="0.3"/>
      <geom name="door_panel" type="box" size="0.012 {W2/2} 0.22" pos="0 {-W2/2} 0" mass="1.5" rgba="0.75 0.75 0.78 1"/>
    </body>
  </worldbody>
</mujoco>
""", task_yaml("door", "spring-closing door", f"body:props/door@0,{-W2},0.05",
                (dx + W2 * math.sin(c), dy - W2 * math.cos(c), dz + 0.05), 5,
                "Success: door free edge within 3 cm of its 60 deg-open position, held 10 steps against the closing spring."))

    (OUT / "README.md").write_text("""# NIST arena STAND-IN (not the official arena)

Generated by `scripts/make_nist_standin.py`. MuJoCo props + Kinema `task.yaml` per task, in exactly the layout the
real Unity export uses (`nist_arena/<task>/`, see TASKS.md handoff contract), so the pipeline can run end to end
before Kaushik's export of the official Ultimate Bots NIST arena lands.

| Task | Mechanism | Success (point within 3 cm of goal, held 10 steps) |
|---|---|---|
| drawer | slide joint, U-handle | handle pulled 15 cm toward the robot (requires hooking the handle) |
| lever_latch | hinge with return spring | lever tip pushed 55 deg down |
| cabinet | vertical hinge | free edge pushed 45 deg open |
| door | vertical hinge, closing spring, heavier | free edge pushed 60 deg open and held |

Robot: Kinema's bundled Franka Panda (`robot: panda`). Dimensions, springs and thresholds are ours (provisional),
chosen for a Panda at the origin. MJCF joint ranges are in degrees (MuJoCo default); they are not NIST apparatus dimensions (NIST has not published them).
""")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
