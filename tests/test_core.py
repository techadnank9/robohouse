import json
from pathlib import Path

import pytest

from hbench.adapters.mock import MockAdapter
from hbench.cli import main
from hbench.hashing import state_hash
from hbench.runner import read_trials, run_suite, run_trial
from hbench.suite import load_suite
from hbench.types import TaskConfig, trial_seed

SUITE = """
suite: t
trials_per_task: 4
base_seed: 7
tasks:
  - {id: walk_flat, category: mobility, scene: WalkFlat, timeout_s: 60, success: reached_goal_without_fall, source: x}
  - {id: open_drawer, category: manipulation, scene: OpenDrawer, timeout_s: 30, success: drawer_open, source: x}
"""


@pytest.fixture
def suite_path(tmp_path):
    p = tmp_path / "s.yaml"
    p.write_text(SUITE)
    return p


def test_state_hash_rounding_and_negzero():
    assert state_hash({"a": [1.00001, -0.0]}) == state_hash({"a": [1.00002, 0.0]})
    assert state_hash({"a": [1.0]}) != state_hash({"a": [1.1]})


def test_trial_seed_stable():
    assert trial_seed(0, 0, 0) == 0
    assert trial_seed(7, 1, 3) == trial_seed(7, 1, 3)
    assert len({trial_seed(0, t, k) for t in range(10) for k in range(10)}) == 100


def test_mock_deterministic():
    task = TaskConfig("stairs", "mobility", "Stairs", 60, "x", "x")
    a = run_trial(MockAdapter(), task, 123, 0, "r")
    b = run_trial(MockAdapter(), task, 123, 0, "r")
    assert a.state_hash == b.state_hash and a.sim_time_s == b.sim_time_s and a.success == b.success


def test_crash_is_recorded_not_raised(suite_path, tmp_path):
    suite = load_suite(suite_path)
    run_dir = run_suite(suite, MockAdapter(crash_task="walk_flat"), tmp_path / "res", "mock")
    recs = read_trials(run_dir)
    assert len(recs) == 8
    assert all(r["failure_reason"] == "crash" for r in recs if r["task_id"] == "walk_flat")


def test_resume_skips_done(suite_path, tmp_path):
    suite = load_suite(suite_path)
    run_dir = run_suite(suite, MockAdapter(), tmp_path / "res", "mock", only=["walk_flat"])
    assert len(read_trials(run_dir)) == 4
    run_suite(suite, MockAdapter(), tmp_path / "res", "mock", resume_run_id=run_dir.name)
    recs = read_trials(run_dir)
    assert len(recs) == 8
    assert len({(r["task_id"], r["trial_index"]) for r in recs}) == 8


def test_cli_run_verify_roundtrip(suite_path, tmp_path):
    out = tmp_path / "res"
    assert main(["run", "--suite", str(suite_path), "--out", str(out), "-q", "--no-report"]) == 0
    run_dir = next(out.iterdir())
    m = json.loads((run_dir / "manifest.json").read_text())
    assert m["seeds"]["per_task"]["walk_flat"] == [trial_seed(7, 0, k) for k in range(4)]
    assert main(["verify", str(run_dir)]) == 0
    v = json.loads((run_dir / "verify.json").read_text())
    assert v["badge"] == "reproduced" and v["checked"] == v["reproduced"] == 8


def test_verify_catches_drift(suite_path, tmp_path):
    out = tmp_path / "res"
    main(["run", "--suite", str(suite_path), "--out", str(out), "-q", "--no-report"])
    run_dir = next(out.iterdir())
    assert main(["verify", str(run_dir), "--adapter-arg", "drift=true"]) == 1
    v = json.loads((run_dir / "verify.json").read_text())
    assert v["badge"] == "drifted" and v["drifted"]


def test_controllers_differ(suite_path, tmp_path):
    suite = load_suite(suite_path)
    a = read_trials(run_suite(suite, MockAdapter("baseline"), tmp_path / "a", "mock"))
    b = read_trials(run_suite(suite, MockAdapter("cautious"), tmp_path / "b", "mock"))
    assert [r["state_hash"] for r in a] != [r["state_hash"] for r in b]


def test_conditions_recorded(tmp_path):
    from hbench.metrics import to_record
    from hbench.types import TrialRaw
    raw = TrialRaw(True, None, 1.0, [{"t": 0, "type": "task_start", "curb_height_m": 0.05}, {"t": 2, "type": "push", "force_N": -120.0}], [], {"robot": [0.0]})
    rec = to_record(raw, run_id="r", task=TaskConfig("c", "mobility", "s", 10, "x", "x"), seed=1, trial_index=0, wall_time_s=0.1)
    assert rec.conditions == {"curb_height_m": 0.05, "push_force_N": -120.0}
