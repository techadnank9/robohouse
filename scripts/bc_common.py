"""Shared Kinema setup for mug imitation experiments (run with Kinema's venv)."""
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT / 'nist_arena/cup_handover_g1/task.yaml'
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('SCENE2MJCF_CACHE', str(ROOT / '.codex-logs/tmp/kinema-cache'))
sys.path.insert(0, str(ROOT / 'examples/kinema_shim'))
import torch
from taskdef.tasks.registry import make_task
from warpsim.backends import make_backend
from warpsim.vecenv import KinemaVecEnv

torch.set_num_threads(1)

class EpisodeEnv(KinemaVecEnv):
    """Keep terminal state/latches available for unambiguous success scoring."""
    preserve = False

    def _reset_ids(self, ids):
        if not self.preserve:
            super()._reset_ids(ids)


def environment(seed=0, spec=SPEC, n=1, backend='mujoco_cpu', device='cpu', single=True):
    task = make_task('spec', spec=str(Path(spec).resolve()))
    be = make_backend(backend, threads=1)
    env = (EpisodeEnv if single else KinemaVecEnv)(task, be, n, seed=seed, device=device, stagger=False)
    return env


def reset(env, seed):
    env.preserve = False
    env.task.gen.manual_seed(seed)
    obs = env.reset()
    env.preserve = True
    return obs


def success(env):
    return bool(env.task.episode_metrics(torch.tensor([0])).get('success', torch.tensor([False]))[0])


def write_args(run, spec, **extra):
    run = Path(run)
    run.mkdir(parents=True, exist_ok=True)
    (run / 'args.json').write_text(json.dumps(dict(task='spec', variant='state',
        cfg=['spec=' + json.dumps(str(Path(spec).resolve()))], **extra), indent=2))
