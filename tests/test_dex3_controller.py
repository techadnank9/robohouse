"""Release must require sustained physical support, never a phase timeout."""
import importlib.util
from pathlib import Path


def load():
    import pytest
    pytest.importorskip("numpy")
    path = Path(__file__).resolve().parents[1] / 'examples/kinema_shim/g1_dex3_handover.py'
    spec = importlib.util.spec_from_file_location('dex3', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_release_support_gate():
    gate = load().SupportGate(steps=5, min_force=2.0)
    for _ in range(100):
        assert not gate.update(0., True)
    for _ in range(4):
        assert not gate.update(3.6, True)
    assert not gate.update(3.6, False)
    for _ in range(4):
        assert not gate.update(3.6, True)
    assert gate.update(3.6, True)


def test_dex3_script_registration_and_physical_handover():
    import pytest
    from hbench.adapters import get_adapter
    from hbench.types import TaskConfig
    root = Path(__file__).resolve().parents[1]
    if not (root / 'third_party/kinema/kinema-modules/.venv-kinema/bin/python').exists():
        pytest.skip('Kinema venv missing')
    spec = 'nist_arena/can_hand_g1_dex3/task.yaml'
    task = TaskConfig('dex3', 'manipulation', 'dex3', 18., 'kinema_success',
                      'hbench stand-in', params={'task_spec': spec,
                      'script': 'g1_dex3_handover'})
    adapter = get_adapter('kinema', task_spec=spec, run_dir=None, script='g1_dex3_handover')
    try:
        assert adapter.info()['controller'] == 'scripted_g1_dex3_handover_full'
        adapter.reset(task, 7)
        raw = adapter.result()
        assert raw.success, raw.failure_reason
        assert raw.sim_time_s > 10.  # complete the carry and supported release
    finally:
        adapter.close()
