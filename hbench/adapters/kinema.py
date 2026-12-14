"""Kinema runs in its own Python/MuJoCo environment over the process protocol."""
from pathlib import Path
import shlex

from .process import ProcessAdapter

ROOT = Path(__file__).resolve().parents[2]
KINEMA = ROOT / 'third_party/kinema/kinema-modules'
DEFAULT_SPEC = KINEMA / '01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml'


class KinemaAdapter(ProcessAdapter):
    name = 'kinema'

    def __init__(self, cmd=None, host=None, port=None, mode='trial', timeout_s=120.0,
                 task_spec=str(DEFAULT_SPEC), run_dir='runs/reach', script=None, script_mode='full'):
        if mode != 'trial':
            raise ValueError('Kinema supports trial mode only')
        if cmd is None and host is None and port is None:
            cmd = shlex.join([str(KINEMA / '.venv-kinema/bin/python'),
                              str(ROOT / 'examples/kinema_shim/kinema_shim.py'),
                              '--task-spec', str(task_spec), '--run-dir', str(run_dir or '')]
                             + (['--script', str(script), '--script-mode', str(script_mode)] if script else []))
        super().__init__(cmd=cmd, host=host, port=port, mode=mode, timeout_s=timeout_s)
