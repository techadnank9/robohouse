"""Kitchen / cafe / office (Sand3D SimReady models) around the G1 Dex3 one-hand can handover.
Visual-only dressing, physics unchanged. The stand-in person's right arm is dropped: the task's receiving palm is that hand.
Usage: python3 scripts/make_scenes_dex3.py -> nist_arena/can_hand_g1_dex3_{kitchen,cafe,office}/
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_scenes_sand3d as m3

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "nist_arena/can_hand_g1_dex3"
props, task = (BASE / "props.xml").read_text(), (BASE / "task.yaml").read_text()
for name, fn in {"kitchen": m3.kitchen, "cafe": m3.cafe, "office": m3.office}.items():
    r, prim, _ = fn()
    prim = [g for g in prim if not any(k in g for k in ('"p_arm_r', '"p_hand_r'))]
    prim = [g.replace('"0.78 ', '"0.95 ') if '"p_' in g else g for g in prim]  # person stands behind the receiving palm
    out = ROOT / f"nist_arena/can_hand_g1_dex3_{name}"; out.mkdir(exist_ok=True)
    p = props.replace("<mujoco>\n", "<mujoco>\n" + r.asset_xml(), 1) if "<mujoco>\n" in props else props.replace("<mujoco>", "<mujoco>\n" + r.asset_xml(), 1)
    p = p.replace("<worldbody>\n", "<worldbody>\n" + "\n".join(prim + r.geoms) + "\n", 1)
    (out / "props.xml").write_text(p)
    (out / "task.yaml").write_text(task.replace("name: ", f"# {name} dressing from scripts/make_scenes_dex3.py\nname: ", 1))
    print("wrote", out.relative_to(ROOT))
