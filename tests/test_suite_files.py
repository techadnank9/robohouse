"""Contract and provenance checks independent of adapter implementation."""
from importlib import import_module
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
SUITES = sorted((ROOT / "suites").glob("*.yaml"))
NIST = "https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark"
REQUIRED = {"id", "category", "scene", "timeout_s", "success", "source", "provisional", "description", "params"}
EXPECTED = {"walk_flat", "ramp_traverse", "curb_step", "step_field", "stairs", "go_through_door", "move_tote", "press_buttons", "turn_valve", "open_drawer"}


def test_required_suites_exist():
    assert {p.stem for p in SUITES} >= {"baseline", "smoke", "workshop"}


@pytest.mark.parametrize("path", SUITES, ids=lambda p: p.stem)
def test_suite_contract_and_provenance(path):
    data = yaml.safe_load(path.read_text())
    assert isinstance(data, dict)
    assert set(data) == {"suite", "trials_per_task", "base_seed", "robot", "controller", "fixed_dt", "tasks"}
    assert data["suite"] == path.stem
    assert type(data["trials_per_task"]) is int and data["trials_per_task"] > 0
    assert type(data["base_seed"]) is int
    assert data["fixed_dt"] > 0
    assert data["tasks"]
    ids = [task["id"] for task in data["tasks"]]
    assert len(ids) == len(set(ids))
    for task in data["tasks"]:
        assert REQUIRED <= task.keys()
        assert task["category"] in {"mobility", "manipulation", "loco_manipulation"}
        for key in ("id", "scene", "success", "source", "description"):
            assert isinstance(task[key], str) and task[key].strip()
        assert task["timeout_s"] > 0
        assert type(task["provisional"]) is bool
        assert isinstance(task["params"], dict)
        provenance = task["params"].get("threshold_source", "")
        assert provenance
        if "provisional" in provenance.lower():
            assert task["provisional"] is True
        if task["provisional"]:
            assert provenance == "provisional (hbench)"
        if path.stem in {"baseline", "smoke"}:
            assert task["source"] == NIST
            assert task["provisional"] is True
            assert {"zone_radius_m", "fall_torso_height_ratio", "out_of_bounds_box_m", "start_pose_jitter_cm", "start_pose_jitter_deg", "object_placement_jitter_cm"} <= task["params"].keys()
        if path.stem == "workshop":
            assert task["source"] == "workshop scene"
            if "TODO" in task["scene"] or "TODO" in task["description"]:
                assert task["provisional"] is True
    if path.stem == "baseline":
        assert set(ids) == EXPECTED
        assert data["trials_per_task"] == 10
    if path.stem == "smoke":
        assert ids == ["walk_flat", "ramp_traverse", "move_tote"]
        assert data["trials_per_task"] == 5


def test_smoke_tasks_match_baseline():
    baseline = yaml.safe_load((ROOT / "suites/baseline.yaml").read_text())
    smoke = yaml.safe_load((ROOT / "suites/smoke.yaml").read_text())
    tasks = {t["id"]: t for t in baseline["tasks"]}
    assert all(task == tasks[task["id"]] for task in smoke["tasks"])


@pytest.mark.parametrize("path", SUITES, ids=lambda p: p.stem)
def test_load_through_package_when_available(path):
    try:
        module = import_module("hbench.suite")
    except ModuleNotFoundError as exc:
        if exc.name != "hbench.suite":
            raise
        pytest.skip("hbench.suite has not been supplied by the core builder yet")
    loader = getattr(module, "load_suite", None)
    if loader is None:
        pytest.skip("hbench.suite.load_suite is not available yet")
    suite = loader(path)
    raw = yaml.safe_load(path.read_text())
    assert suite.suite == raw["suite"]
    assert suite.trials_per_task == raw["trials_per_task"]
    assert [task.id for task in suite.tasks] == [task["id"] for task in raw["tasks"]]
