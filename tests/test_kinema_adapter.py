from pathlib import Path

import pytest

from hbench.adapters import get_adapter
from hbench.hashing import state_hash
from hbench.types import TaskConfig

ROOT = Path(__file__).resolve().parents[1]
KINEMA = ROOT / 'third_party/kinema/kinema-modules'


def test_registered_defaults():
    adapter = get_adapter('kinema')
    assert adapter.name == 'kinema'
    assert '.venv-kinema/bin/python' in adapter._kwargs['cmd']
    adapter.close()


@pytest.mark.skipif(not (KINEMA / '.venv-kinema/bin/python').exists(), reason='Kinema venv missing')
def test_seeded_trials_reproduce():
    task = TaskConfig('tutorial_reach', 'manipulation', 'tutorial_reach', 3.0,
                      'kinema_success', 'Kinema tutorial (Unity export)', params={
                          'task_spec': str(KINEMA / '01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml')})
    batches = []
    initial_poses = []
    for _ in range(2):
        adapter = get_adapter('kinema', run_dir=None)
        try:
            info = adapter.info()
            assert info['sim'] == 'kinema'
            assert info['controller'] == 'zero_policy'
            assert len(info['task_spec_sha256']) == 64
            hashes = []
            for seed in (17, 18, 19):
                adapter.reset(task, seed)
                raw = adapter.result()
                assert raw.final_state['qpos']
                assert raw.sim_time_s > 0
                assert raw.pose_trace
                assert raw.events[0]['policy_latency_ms_mean'] >= 0
                assert raw.events[0]['physics_step_ms_mean'] > 0
                assert raw.success or raw.failure_reason == 'timeout'
                hashes.append(state_hash(raw.final_state))
                initial_poses.append(raw.pose_trace[0])
            batches.append(hashes)
        finally:
            adapter.close()
    assert batches[0] == batches[1]
    # Zero position-offset actions converge to home, so terminal hashes may
    # match across different seeds. Reset poses must still reflect reset noise.
    assert initial_poses[:3] == initial_poses[3:]
    assert len({tuple(pose) for pose in initial_poses[:3]}) > 1
