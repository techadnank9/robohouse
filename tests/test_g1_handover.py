"""Scripted G1 hand-over: plan reachable, gates hold, sim preview deterministic (no robot needed)."""
import pytest

pytest.importorskip("mujoco")
from hbench.handover_plan import MODEL, plan  # noqa: E402
from hbench.adapters import g1_handover as H  # noqa: E402
from hbench.types import TaskConfig  # noqa: E402

pytestmark = pytest.mark.skipif(not MODEL.exists(), reason="run scripts/fetch_g1.sh")
TASK = TaskConfig("drink_handover", "manipulation", "t", 60, "x", "x")


def test_plan_reaches_every_waypoint_without_body_contact():
    p = plan()
    assert max(p["errors_m"].values()) < 0.005
    assert all(not c for c in p["collisions"].values())


def test_hardware_refused_without_allow_motion():
    with pytest.raises(PermissionError):
        H.G1HandoverAdapter(backend="unitree", net="en0")


def test_joint_speed_capped():
    assert H.G1HandoverAdapter(max_joint_speed=5).vmax == 1.0


def test_preview_runs_and_is_deterministic():
    def once():
        a = H.G1HandoverAdapter()
        a.reset(TASK, 0)
        while not a.done():
            a.step()
        return a.result()
    r1, r2 = once(), once()
    assert r1.success and r1.final_state == r2.final_state


def test_operator_abort_retracts_and_releases():
    a = H.G1HandoverAdapter()
    a.reset(TASK, 0)
    orig = a._buttons
    calls = {"n": 0}

    def buttons():
        calls["n"] += 1
        b = orig()
        if calls["n"] > 60:          # press B part-way through the reach
            b = dict(b, B=True)
        return b
    a._buttons = buttons
    a.step()
    r = a.result()
    assert not r.success and any(e["type"].startswith("operator_abort") for e in r.events)
    assert any(e["type"] == "at_home_abort" for e in r.events)     # retract completed even with B held
    assert a.arm.weight == 0.0
