"""Kitchen, cafe and office around the G1 mug handover, furnished with real 3D models from Sand3D SimReady
(CC-BY-4.0, NVIDIA SimReady assets rewritten as sand3d programs; meshes from scripts/sand3d_export.py).
All added geoms are visual only (contype=0 conaffinity=0): physics and benchmark results are unchanged.
Usage: python3 scripts/make_scenes_sand3d.py   -> nist_arena/cup_handover_g1_{kitchen,cafe,office}/
"""
import json, math
from pathlib import Path
import make_scenes as ms  # walls, person, primitive helpers

SX, SY = 4.0, 4.0                 # room half-size (m): the room spans 8 x 8 m
BX = 0.4 + SX                     # back wall x
DX = BX - 2.6                     # shift for things placed against the back wall (designed for a 2.6 m wall)
DY = SY - 2.2                     # shift for things placed against the side walls

ROOT = Path(__file__).resolve().parents[1]
META = json.loads((ROOT / "assets/sand3d/assets.json").read_text())
V = ms.V


def spread(x, y):
    """Map a layout made for the small 4.4 x 4.4 m room into the big room: back-wall items stay on the back wall,
    side-wall items on the side walls, everything else spreads out proportionally."""
    x = x + DX if x > 1.9 else (x * 1.6 if x < -0.5 else x)
    y = y + math.copysign(DY, y) if abs(y) > 1.6 else y * 1.5
    return x, y


class Room:
    def __init__(self):
        self.assets, self.geoms, self.n = set(), [], 0

    def put(self, asset, x, y, z=0.0, yaw=0, rgba="0.8 0.8 0.8 1"):
        x, y = spread(x, y)
        """Place an asset so its bounding box sits centred on (x, y) with its bottom at z; yaw in degrees."""
        lo, hi = META[asset]["min"], META[asset]["max"]
        cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2
        a = math.radians(yaw); c, s = math.cos(a), math.sin(a)
        px, py = x - (c * cx - s * cy), y - (s * cx + c * cy)
        q = f"{math.cos(a/2):.5f} 0 0 {math.sin(a/2):.5f}"
        self.assets.add(asset); self.n += 1
        self.geoms.append(f'    <geom name="s3d_{self.n}_{asset[:24]}" type="mesh" mesh="m_{asset}" pos="{px:.3f} {py:.3f} {z - lo[2]:.3f}" '
                          f'quat="{q}" rgba="{rgba}" {V}/>')

    def asset_xml(self):
        return "  <asset>\n" + "\n".join(
            f'    <mesh name="m_{a}" file="../../assets/sand3d/{a}.stl"/>' for a in sorted(self.assets)) + "\n  </asset>\n"


def kitchen():
    r = Room()
    g = ms.room("0.82 0.80 0.76 1", "0.93 0.91 0.86 1", size=(SX, SY), h=3.0)
    g += [ms.box("k_backsplash", f"{BX-0.01} 0 1.35", "0.01 1.6 0.25", "0.55 0.70 0.75 1"),
          ms.box("k_window", f"0.4 {SY-0.03} 1.5", "0.6 0.01 0.45", "0.60 0.80 0.95 1")]
    r.put("facilitySystem_kitchenette_module_a01", 2.25, 0.0, rgba="0.62 0.44 0.27 1")
    r.put("refrigerator_d01", 2.15, -1.55, yaw=180, rgba="0.86 0.87 0.90 1")
    r.put("fixture_island_a01", 1.35, 1.35, rgba="0.92 0.90 0.86 1")
    r.put("stool_mobile_padded_vinyl_a01", 1.05, 0.85, rgba="0.20 0.20 0.22 1")
    r.put("stool_mobile_padded_vinyl_a01", 1.65, 0.85, rgba="0.20 0.20 0.22 1")
    r.put("kitchenware_pan_b01", 1.15, 1.40, z=0.90, rgba="0.15 0.15 0.16 1")
    r.put("kitchenware_cuttingBoard_f01", 1.55, 1.45, z=0.90, yaw=90, rgba="0.72 0.52 0.30 1")
    r.put("kitchenware_bowl_k01", 1.75, 1.30, z=0.90, rgba="0.95 0.95 0.92 1")
    r.put("food_beverage_bottledDrink_b01", 1.85, 1.50, z=0.90, rgba="0.15 0.55 0.25 0.9")
    r.put("container_jar_glass_red_a02", 1.40, 1.20, z=0.90, rgba="0.80 0.20 0.15 1")
    r.put("water_cooler_a01", -1.2, 1.85, rgba="0.85 0.88 0.92 1")
    r.put("lamp_ceiling_1m_rectangle_a01", 0.8, 0.0, z=2.25, rgba="0.95 0.93 0.85 1")
    r.put("blinds_window_2m_closed_a01", 0.4, 2.12, z=1.25, yaw=90, rgba="0.95 0.95 0.95 1")
    r.put("box_corrugated_brown_b10", -1.3, -1.8, rgba="0.65 0.48 0.30 1")
    r.put("storage_shelf_basic_a01", -2.4, -2.1, yaw=90, rgba="0.55 0.40 0.25 1")
    r.put("table_metal_stainless_a03", -1.6, 1.0, rgba="0.85 0.85 0.86 1")
    r.put("kitchenware_pan_b01", -1.8, 1.0, z=0.85, rgba="0.15 0.15 0.16 1")
    r.put("kitchenware_bowl_k01", -1.4, 1.0, z=0.85, rgba="0.95 0.95 0.92 1")
    r.put("fixture_cabinet_b01", 2.3, 1.2, rgba="0.62 0.44 0.27 1")
    r.put("washBasin_a01", -2.3, 2.1, z=0.45, rgba="0.95 0.95 0.95 1")
    return r, g + ms.person("0.20 0.45 0.70 1", "0.18 0.20 0.28 1"), "0.80 0.62 0.42 1"


def cafe():
    r = Room()
    g = ms.room("0.48 0.32 0.20 1", "0.30 0.24 0.20 1", size=(SX, SY), h=3.0)
    g += [ms.box("c_menu", f"{BX-0.030} 0 1.95", "0.01 1.0 0.35", "0.08 0.08 0.08 1"),
          ms.box("c_menu_line1", f"{BX-0.045} 0 2.10", "0.002 0.8 0.015", "0.95 0.95 0.9 1"),
          ms.box("c_menu_line2", f"{BX-0.045} 0 1.98", "0.002 0.7 0.015", "0.95 0.95 0.9 1")]
    r.put("table_metal_stainless_a03", 2.2, 0.0, yaw=90, rgba="0.70 0.70 0.72 1")  # service counter
    r.put("dishware_cup_paper_a01", 2.15, -0.5, z=0.85, rgba="0.95 0.95 0.95 1")
    r.put("dishware_cup_paper_a01", 2.20, -0.35, z=0.85, rgba="0.95 0.95 0.95 1")
    r.put("food_beverage_bottledDrink_b01", 2.2, 0.4, z=0.85, rgba="0.75 0.45 0.10 0.9")
    r.put("sofa_soft_b03", 0.4, 1.85, rgba="0.45 0.25 0.18 1")
    r.put("furniture_table_coffee_low_a01", 0.4, 1.15, yaw=90, rgba="0.30 0.20 0.12 1")
    r.put("misc_glass_vase_a01", 0.2, 1.15, z=0.44, rgba="0.60 0.85 0.75 0.8")
    r.put("dishware_cup_paper_a01", 0.6, 1.10, z=0.44, rgba="0.95 0.95 0.95 1")
    r.put("table_bedside_b01", -1.2, 1.8, rgba="0.35 0.22 0.13 1")
    r.put("lamp_table_bedside_a01", -1.2, 1.8, z=0.89, rgba="1.0 0.85 0.55 1")
    r.put("stool_mobile_padded_vinyl_a01", 1.7, -0.6, rgba="0.55 0.25 0.15 1")
    r.put("stool_mobile_padded_vinyl_a01", 1.7, 0.6, rgba="0.55 0.25 0.15 1")
    r.put("lamp_ceiling_1m_rectangle_a01", 1.2, 0.0, z=2.25, rgba="1.0 0.80 0.45 1")
    r.put("water_cooler_a01", -1.3, -1.8, rgba="0.85 0.88 0.92 1")
    r.put("sofa_soft_b02" if False else "sofa_soft_b03", -2.0, -2.1, yaw=180, rgba="0.25 0.35 0.30 1")
    r.put("furniture_table_coffee_low_a01", -2.0, -1.3, yaw=90, rgba="0.30 0.20 0.12 1")
    r.put("dishware_cup_paper_a01", -2.1, -1.3, z=0.44, rgba="0.95 0.95 0.95 1")
    r.put("table_bedside_b01", 1.5, -2.1, rgba="0.35 0.22 0.13 1")
    r.put("lamp_table_bedside_a01", 1.5, -2.1, z=0.89, rgba="1.0 0.85 0.55 1")
    r.put("misc_glass_vase_a01", 2.2, 0.8, z=0.85, rgba="0.60 0.85 0.75 0.8")
    return r, g + ms.person("0.85 0.30 0.25 1", "0.20 0.20 0.22 1", skin="0.55 0.38 0.28 1"), "0.35 0.22 0.13 1"


def office():
    r = Room()
    g = ms.room("0.42 0.45 0.50 1", "0.88 0.90 0.92 1", size=(SX, SY), h=3.0)
    g += [ms.box("o_whiteboard", f"{BX-0.020} 0 1.45", "0.01 1.0 0.55", "0.98 0.98 0.98 1"),
          ms.box("o_wb_note1", f"{BX-0.035} -0.5 1.6", "0.002 0.12 0.12", "1.0 0.85 0.2 1"),
          ms.box("o_wb_note2", f"{BX-0.035} -0.2 1.4", "0.002 0.12 0.12", "0.4 0.8 1.0 1"),
          ms.box("o_window", f"0.4 {SY-0.03} 1.45", "1.2 0.01 0.6", "0.65 0.82 0.95 1")]
    for i, y in enumerate([-1.45, 1.45]):
        r.put("desk_a01", 1.7, y, rgba="0.90 0.88 0.84 1")
        r.put("chair_office_amf_black_a01", 1.05, y, yaw=180, rgba="0.12 0.12 0.14 1")
    g += [ms.box("o_monitor0", f"{1.95+DX} {-1.45*1.5} 1.02", "0.02 0.30 0.18", "0.08 0.08 0.10 1"),
          ms.box("o_monitor1", f"{1.95+DX} {1.45*1.5} 1.02", "0.02 0.30 0.18", "0.08 0.08 0.10 1")]
    r.put("cabinet_file_a02", 2.35, -0.2, yaw=90, rgba="0.70 0.72 0.75 1")
    r.put("water_cooler_a01", -1.3, 1.85, rgba="0.85 0.88 0.92 1")
    r.put("misc_glass_vase_a01", 1.55, 1.2, z=0.76, rgba="0.60 0.85 0.75 0.8")
    r.put("box_corrugated_brown_b10", -1.3, -1.85, rgba="0.65 0.48 0.30 1")
    r.put("box_corrugated_brown_b10", -0.85, -1.85, rgba="0.70 0.55 0.35 1")
    r.put("lamp_ceiling_1m_rectangle_a01", 0.8, 0.0, z=2.3, rgba="1.0 1.0 0.95 1")
    r.put("blinds_window_2m_closed_a01", 0.4, 2.12, z=1.6, yaw=90, rgba="0.95 0.95 0.95 1")
    for y in (-0.8, 0.8):
        r.put("desk_a01", -2.0, y, yaw=180, rgba="0.90 0.88 0.84 1")
        r.put("chair_office_amf_black_a01", -1.3, y, rgba="0.12 0.12 0.14 1")
    r.put("storage_shelf_basic_a01", 2.4, 2.1, rgba="0.70 0.72 0.75 1")
    r.put("cabinet_file_a02", -2.4, 2.1, rgba="0.70 0.72 0.75 1")
    return r, g + ms.person("0.95 0.95 0.95 1", "0.25 0.28 0.35 1", skin="0.95 0.80 0.70 1", hair="0.55 0.40 0.20 1"), "0.70 0.72 0.75 1"


if __name__ == "__main__":
    props, task = (ms.BASE / "props.xml").read_text(), (ms.BASE / "task.yaml").read_text()
    for name, fn in {"kitchen": kitchen, "cafe": cafe, "office": office}.items():
        r, prim, table_rgba = fn()
        out = ROOT / f"nist_arena/cup_handover_g1_{name}"; out.mkdir(exist_ok=True)
        p = props.replace('rgba="0.45 0.35 0.25 1"/>', f'rgba="{table_rgba}"/>', 1)
        p = p.replace("<mujoco>\n", "<mujoco>\n" + r.asset_xml(), 1)
        p = p.replace("  <worldbody>\n", "  <worldbody>\n" + "\n".join(prim + r.geoms) + "\n", 1)
        p = p.replace("<!-- hbench-built", f"<!-- {name}: visual-only room with Sand3D SimReady models (CC-BY-4.0, see assets/sand3d/assets.json) from scripts/make_scenes_sand3d.py. hbench-built", 1)
        (out / "props.xml").write_text(p)
        (out / "task.yaml").write_text(task.replace('name: "standin_cup_handover_g1"', f'name: "standin_cup_handover_g1_{name}"'))
        print("wrote", out.relative_to(ROOT), r.n, "Sand3D models +", len(prim), "primitives")
