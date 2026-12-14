"""Dress the G1 mug-handover task in realistic rooms (kitchen, cafe, office), each with a person receiving the mug.
Every added geom is visual only (contype=0 conaffinity=0), so the physics and the benchmark result are unchanged;
only what Unity draws changes. Writes nist_arena/cup_handover_g1_<room>/ (task.yaml + props.xml).
Usage: python3 scripts/make_scenes.py
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "nist_arena/cup_handover_g1"
V = 'contype="0" conaffinity="0" group="1"'


def box(name, pos, size, rgba, quat="1 0 0 0"):
    return f'    <geom name="{name}" type="box" pos="{pos}" size="{size}" quat="{quat}" rgba="{rgba}" {V}/>'


def cyl(name, pos, r, h, rgba):
    return f'    <geom name="{name}" type="cylinder" pos="{pos}" size="{r} {h}" rgba="{rgba}" {V}/>'


def sph(name, pos, r, rgba):
    return f'    <geom name="{name}" type="sphere" pos="{pos}" size="{r}" rgba="{rgba}" {V}/>'


def cap(name, a, b, r, rgba):
    return f'    <geom name="{name}" type="capsule" fromto="{a} {b}" size="{r}" rgba="{rgba}" {V}/>'


def person(shirt, pants, skin="0.86 0.68 0.55 1", hair="0.15 0.10 0.07 1"):
    """Adult standing across the table, facing the robot, right hand reaching for the mug."""
    x = 0.78
    return [
        cap("p_leg_l", f"{x} 0.10 0.06", f"{x} 0.10 0.86", 0.065, pants),
        cap("p_leg_r", f"{x} -0.10 0.06", f"{x} -0.10 0.86", 0.065, pants),
        box("p_shoe_l", f"{x - 0.04} 0.10 0.03", "0.12 0.05 0.03", "0.12 0.12 0.14 1"),
        box("p_shoe_r", f"{x - 0.04} -0.10 0.03", "0.12 0.05 0.03", "0.12 0.12 0.14 1"),
        cap("p_hips", f"{x} -0.13 0.92", f"{x} 0.13 0.92", 0.09, pants),
        cap("p_torso", f"{x} 0 0.98", f"{x} 0 1.36", 0.17, shirt),
        cap("p_shoulders", f"{x} -0.2 1.40", f"{x} 0.2 1.40", 0.07, shirt),
        cyl("p_neck", f"{x} 0 1.50", 0.045, 0.05, skin),
        sph("p_head", f"{x} 0 1.63", 0.105, skin),
        sph("p_hair", f"{x + 0.02} 0 1.67", 0.1, hair),
        cap("p_arm_l_up", f"{x} 0.22 1.40", f"{x + 0.02} 0.25 1.12", 0.045, shirt),
        cap("p_arm_l_lo", f"{x + 0.02} 0.25 1.12", f"{x - 0.02} 0.24 0.88", 0.04, skin),
        cap("p_arm_r_up", f"{x} -0.22 1.40", "0.60 -0.14 1.12", 0.045, shirt),
        cap("p_arm_r_lo", "0.60 -0.14 1.12", "0.36 -0.05 0.96", 0.04, skin),
        sph("p_hand_r", "0.335 -0.04 0.955", 0.045, skin),
    ]


def room(floor, wall, size=(2.2, 2.2), h=2.6):
    sx, sy = size
    return [
        box("floor_finish", f"0.4 0 -0.002", f"{sx} {sy} 0.004", floor),
        box("wall_back", f"{0.4 + sx} 0 {h/2}", f"0.03 {sy} {h/2}", wall),
        box("wall_left", f"0.4 {sy} {h/2}", f"{sx} 0.03 {h/2}", wall),
        box("wall_right_low", f"-1.2 {-sy} {h/2}", f"0.6 0.03 {h/2}", wall),
        box("wall_behind", f"{0.4 - sx} 0 {h/2}", f"0.03 {sy} {h/2}", wall),
    ]


def kitchen():
    g = room("0.80 0.78 0.74 1", "0.93 0.91 0.86 1")
    wood, top, steel = "0.55 0.38 0.22 1", "0.20 0.20 0.22 1", "0.75 0.77 0.80 1"
    for i, y in enumerate([-1.5, -0.9, -0.3, 0.3, 0.9, 1.5]):  # lower cabinets + doors along back wall
        g.append(box(f"k_cab{i}", f"2.33 {y} 0.44", "0.27 0.29 0.44", wood))
        g.append(box(f"k_door{i}", f"2.05 {y} 0.46", "0.008 0.26 0.38", "0.62 0.44 0.27 1"))
        g.append(box(f"k_knob{i}", f"2.035 {y + 0.2} 0.70", "0.01 0.04 0.008", steel))
        g.append(box(f"k_upper{i}", f"2.45 {y} 1.85", "0.17 0.29 0.35", "0.96 0.95 0.92 1"))
    g += [
        box("k_counter", "2.33 0 0.90", "0.30 1.80 0.03", top),
        box("k_backsplash", "2.59 0 1.20", "0.01 1.80 0.28", "0.55 0.70 0.75 1"),
        box("k_sink", "2.30 0.6 0.925", "0.20 0.28 0.008", steel),
        cap("k_tap", "2.48 0.6 0.93", "2.48 0.6 1.15", 0.015, steel),
        cap("k_tap2", "2.48 0.6 1.15", "2.36 0.6 1.15", 0.015, steel),
        box("k_hob", "2.30 -0.6 0.93", "0.24 0.30 0.006", "0.05 0.05 0.06 1"),
        box("k_fridge", "2.25 -2.0 1.0", "0.35 0.18 1.0", steel),
        box("k_fridge_handle", "1.89 -1.9 1.2", "0.01 0.015 0.35", "0.4 0.4 0.42 1"),
        cyl("k_kettle", "2.30 -0.6 1.03", 0.08, 0.10, "0.85 0.15 0.15 1"),
        cyl("k_bottle1", "2.30 1.2 1.06", 0.035, 0.13, "0.15 0.55 0.25 0.9"),
        cyl("k_bottle2", "2.22 1.32 1.04", 0.035, 0.11, "0.75 0.45 0.10 0.9"),
        cyl("k_jar", "2.35 -1.2 1.0", 0.06, 0.07, "0.95 0.85 0.55 1"),
        box("k_bread", "2.30 0.0 0.98", "0.12 0.18 0.05", "0.70 0.45 0.20 1"),
        cyl("k_plant_pot", "2.35 1.6 1.0", 0.08, 0.07, "0.65 0.35 0.25 1"),
        sph("k_plant", "2.35 1.6 1.17", 0.14, "0.20 0.55 0.25 1"),
        box("k_window", "0.4 2.17 1.5", "0.6 0.01 0.45", "0.60 0.80 0.95 1"),
        box("k_window_frame", "0.4 2.16 1.5", "0.64 0.008 0.49", "0.95 0.95 0.95 1"),
        cyl("k_pendant1", "0.6 0 2.15", 0.12, 0.07, "0.95 0.75 0.30 1"),
        cyl("k_pendant_cord", "0.6 0 2.45", 0.005, 0.25, "0.1 0.1 0.1 1"),
        box("k_island_stool_seat", "0.95 0.65 0.72", "0.18 0.18 0.03", "0.30 0.30 0.32 1"),
        cyl("k_island_stool_leg", "0.95 0.65 0.36", 0.03, 0.36, steel),
    ]
    return g + person("0.20 0.45 0.70 1", "0.18 0.20 0.28 1"), "0.80 0.62 0.42 1"


def cafe():
    g = room("0.48 0.32 0.20 1", "0.30 0.24 0.20 1")
    g += [
        box("c_bar", "2.25 0 0.55", "0.30 1.8 0.55", "0.25 0.16 0.10 1"),
        box("c_bar_top", "2.25 0 1.11", "0.34 1.85 0.025", "0.85 0.82 0.75 1"),
        box("c_espresso", "2.35 -0.5 1.32", "0.20 0.30 0.20", "0.70 0.70 0.72 1"),
        box("c_espresso_top", "2.35 -0.5 1.53", "0.18 0.28 0.01", "0.15 0.15 0.15 1"),
        box("c_menu", "2.57 0 1.95", "0.01 1.0 0.35", "0.08 0.08 0.08 1"),
        box("c_menu_line1", "2.555 0 2.10", "0.002 0.8 0.015", "0.95 0.95 0.9 1"),
        box("c_menu_line2", "2.555 0 1.98", "0.002 0.7 0.015", "0.95 0.95 0.9 1"),
        box("c_menu_line3", "2.555 0 1.86", "0.002 0.75 0.015", "0.95 0.95 0.9 1"),
        box("c_shelf", "2.55 0.9 1.55", "0.05 0.6 0.012", "0.45 0.30 0.18 1"),
    ]
    for i, (x, y) in enumerate([(-0.9, 1.2), (-0.9, -1.2), (1.2, 1.5)]):  # small round tables + chairs
        g += [cyl(f"c_tab{i}", f"{x} {y} 0.74", 0.35, 0.015, "0.92 0.90 0.85 1"),
              cyl(f"c_tab_leg{i}", f"{x} {y} 0.37", 0.03, 0.37, "0.15 0.15 0.15 1"),
              box(f"c_chair{i}", f"{x + 0.5} {y} 0.45", "0.2 0.2 0.025", "0.55 0.25 0.15 1"),
              box(f"c_chair_back{i}", f"{x + 0.68} {y} 0.72", "0.02 0.2 0.25", "0.55 0.25 0.15 1"),
              cyl(f"c_cup{i}", f"{x} {y + 0.1} 0.80", 0.04, 0.05, "0.95 0.95 0.95 1")]
    for i, y in enumerate([-0.6, 0, 0.6]):
        g += [cyl(f"c_lamp{i}", f"1.4 {y} 2.1", 0.10, 0.08, "1.0 0.80 0.40 1"),
              cyl(f"c_cord{i}", f"1.4 {y} 2.4", 0.004, 0.22, "0.1 0.1 0.1 1")]
    for i, y in enumerate([-0.8, 0.8, 1.4]):
        g += [cyl(f"c_jar{i}", f"2.55 {y} 1.64", 0.05, 0.08, "0.80 0.60 0.35 0.9")]
    g += [cyl("c_plant_pot", "1.6 -1.8 0.25", 0.2, 0.25, "0.85 0.85 0.85 1"),
          sph("c_plant", "1.6 -1.8 0.85", 0.38, "0.18 0.45 0.20 1")]
    return g + person("0.85 0.30 0.25 1", "0.20 0.20 0.22 1", skin="0.55 0.38 0.28 1"), "0.35 0.22 0.13 1"


def office():
    g = room("0.42 0.45 0.50 1", "0.88 0.90 0.92 1")
    g += [box("o_whiteboard", "2.58 0 1.45", "0.01 1.0 0.55", "0.98 0.98 0.98 1"),
          box("o_wb_frame", "2.585 0 1.45", "0.008 1.04 0.59", "0.6 0.6 0.62 1"),
          box("o_wb_note1", "2.565 -0.5 1.6", "0.002 0.12 0.12", "1.0 0.85 0.2 1"),
          box("o_wb_note2", "2.565 -0.2 1.4", "0.002 0.12 0.12", "0.4 0.8 1.0 1"),
          box("o_wb_note3", "2.565 0.3 1.65", "0.002 0.12 0.12", "1.0 0.5 0.6 1"),
          box("o_window", "0.4 2.17 1.45", "1.2 0.01 0.6", "0.65 0.82 0.95 1")]
    for i, y in enumerate([-1.4, 1.4]):  # desks with monitors and chairs
        g += [box(f"o_desk{i}", f"1.6 {y} 0.74", "0.40 0.70 0.02", "0.90 0.88 0.84 1"),
              box(f"o_desk_leg{i}a", f"1.6 {y - 0.6} 0.37", "0.35 0.02 0.37", "0.3 0.3 0.32 1"),
              box(f"o_desk_leg{i}b", f"1.6 {y + 0.6} 0.37", "0.35 0.02 0.37", "0.3 0.3 0.32 1"),
              box(f"o_monitor{i}", f"1.85 {y} 1.05", "0.02 0.30 0.18", "0.08 0.08 0.10 1"),
              box(f"o_screen{i}", f"1.83 {y} 1.05", "0.002 0.28 0.16", "0.20 0.45 0.75 1"),
              cyl(f"o_stand{i}", f"1.87 {y} 0.82", 0.02, 0.07, "0.2 0.2 0.2 1"),
              box(f"o_keyboard{i}", f"1.55 {y} 0.77", "0.07 0.22 0.01", "0.15 0.15 0.15 1"),
              box(f"o_chair_seat{i}", f"1.05 {y} 0.48", "0.24 0.24 0.04", "0.15 0.15 0.18 1"),
              box(f"o_chair_back{i}", f"0.82 {y} 0.80", "0.03 0.22 0.28", "0.15 0.15 0.18 1"),
              cyl(f"o_chair_post{i}", f"1.05 {y} 0.24", 0.03, 0.22, "0.3 0.3 0.3 1")]
    g += [cyl("o_plant_pot", "2.3 1.9 0.25", 0.18, 0.25, "0.95 0.95 0.95 1"),
          sph("o_plant", "2.3 1.9 0.82", 0.35, "0.20 0.55 0.28 1"),
          box("o_cabinet", "2.35 -1.8 0.55", "0.22 0.35 0.55", "0.70 0.72 0.75 1"),
          cyl("o_light1", "0.6 0 2.55", 0.4, 0.02, "1.0 1.0 0.95 1")]
    return g + person("0.95 0.95 0.95 1", "0.25 0.28 0.35 1", skin="0.95 0.80 0.70 1", hair="0.55 0.40 0.20 1"), "0.70 0.72 0.75 1"


ROOMS = {"kitchen": kitchen, "cafe": cafe, "office": office}

if __name__ == "__main__":
    props, task = (BASE / "props.xml").read_text(), (BASE / "task.yaml").read_text()
    for name, fn in ROOMS.items():
        geoms, table_rgba = fn()
        out = ROOT / f"nist_arena/cup_handover_g1_{name}"
        out.mkdir(exist_ok=True)
        p = props.replace('rgba="0.45 0.35 0.25 1"/>', f'rgba="{table_rgba}"/>', 1)
        p = p.replace("  <worldbody>\n", "  <worldbody>\n" + "\n".join(geoms) + "\n", 1)
        p = p.replace("<!-- hbench-built", f"<!-- {name} dressing: visual-only geoms (no contacts) added by scripts/make_scenes.py. hbench-built", 1)
        (out / "props.xml").write_text(p)
        (out / "task.yaml").write_text(task.replace('name: "standin_cup_handover_g1"', f'name: "standin_cup_handover_g1_{name}"'))
        print("wrote", out.relative_to(ROOT), len(geoms), "visual geoms")
