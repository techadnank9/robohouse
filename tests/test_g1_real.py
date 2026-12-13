"""Safety gates of the physical-G1 adapter, exercised on its MuJoCo backend (no robot, no SDK needed)."""
import pytest

pytest.importorskip("mujoco")
pytest.importorskip("torch")
from hbench.adapters import g1_real  # noqa: E402
from hbench.types import TaskConfig  # noqa: E402

pytestmark = pytest.mark.skipif(not g1_real.SCENE.exists(), reason="run scripts/fetch_g1.sh")
TASK = TaskConfig("walk", "mobility", "flat", 2, "x", "x", params={"cmd_vx_mps": 0.9, "duration_s": 30})


def test_physical_backend_refuses_without_allow_motion():
    with pytest.raises(PermissionError):
        g1_real.G1RealAdapter(backend="unitree", net="en0")


def test_speed_and_duration_capped():
    a = g1_real.G1RealAdapter()
    a.reset(TASK, 0)
    assert a.cmd_vx == g1_real.VX_CAP and a.duration == g1_real.TRIAL_CAP_S


def test_tilt_halts_session_and_blocks_further_motion():
    a = g1_real.G1RealAdapter(tilt_limit_deg=0.01)   # any wobble counts as a fall
    a.reset(TaskConfig("walk", "mobility", "flat", 2, "x", "x", params={"cmd_vx_mps": 0.3, "duration_s": 2}), 0)
    while not a.done():
        a.step()
    assert a.result().failure_reason == "fall" and a.halted
    assert a.be.damping
    with pytest.raises(RuntimeError, match="halted"):
        a.reset(TASK, 1)


def test_sim_dry_run_completes_and_is_deterministic():
    def run():
        a = g1_real.G1RealAdapter()
        a.reset(TaskConfig("walk", "mobility", "flat", 2, "x", "x", params={"cmd_vx_mps": 0.3, "duration_s": 2}), 0)
        while not a.done():
            a.step()
        return a.result()
    r1, r2 = run(), run()
    assert r1.success and r1.final_state == r2.final_state
