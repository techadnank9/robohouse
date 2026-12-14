"""Build chosen Sand3D SimReady programs (CC-BY-4.0, huggingface.co/datasets/Sandflow/sand3d-simready) and export
each as a Z-up binary STL in metres for MuJoCo/Kinema. Run with the sand3d venv:
  .venv-sand3d/bin/python scripts/sand3d_export.py third_party/sand3d_assets/simready_train.parquet assets/sand3d
"""
import json, sys, traceback
from pathlib import Path
import numpy as np, pandas as pd
import sand3d as s3d

PICK = ["refrigerator_d01", "facilitySystem_kitchenette_module_a01", "fixture_island_a01", "sofa_soft_b03",
        "furniture_table_coffee_low_a01", "chair_office_amf_black_a01", "desk_a01", "stool_mobile_padded_vinyl_a01",
        "table_bedside_b01", "lamp_table_bedside_a01", "storage_shelf_basic_a01", "kitchenware_pan_b01",
        "kitchenware_cuttingBoard_f01", "kitchenware_bowl_k01", "food_beverage_bottledDrink_b01",
        "container_jar_glass_red_a02", "misc_glass_vase_a01", "water_cooler_a01", "washBasin_a01",
        "lamp_ceiling_1m_rectangle_a01", "blinds_window_2m_closed_a01", "dishware_cup_paper_a01",
        "box_corrugated_brown_b10", "cabinet_file_a02", "table_metal_stainless_a03", "fixture_cabinet_b01"]
src, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
df = pd.read_parquet(src, columns=["asset_id", "program", "entry", "attribution", "license"])
df["name"] = df.asset_id.str.replace("simready:", "", regex=False)
meta = {}
for name in PICK:
    row = df[df.name == name]
    if row.empty:
        print("missing", name); continue
    row = row.iloc[0]
    try:
        import bpy
        bpy.ops.wm.read_factory_settings(use_empty=True)
        ns = {"__name__": "sand3d_program"}
        exec(compile(row.program, name, "exec"), ns)
        obj = ns[row.entry]() if row.entry else ns.get("result") or ns.get("model")
        if obj is None:  # program built it as it ran: export everything in the scene
            obj = s3d.group(name, *[o for o in bpy.data.objects if o.type == "MESH"])
        path = out / f"{name}.stl"
        s3d.export(obj, str(path))
        # bounding box from the STL (binary: 80 header + uint32 + 50 bytes per tri)
        raw = path.read_bytes(); n = int.from_bytes(raw[80:84], "little")
        tri = np.frombuffer(raw[84:84 + 50 * n], dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))["v"].reshape(-1, 3)
        lo, hi = tri.min(0), tri.max(0)
        meta[name] = {"tris": n, "min": lo.round(3).tolist(), "max": hi.round(3).tolist(),
                      "license": row.license, "attribution": row.attribution}
        print(f"ok {name}: {n} tris, size {np.round(hi - lo, 2).tolist()} m")
    except Exception as e:
        print("FAIL", name, type(e).__name__, str(e)[:160])
(out / "assets.json").write_text(json.dumps(meta, indent=1))
