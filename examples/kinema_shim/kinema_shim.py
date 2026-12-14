"""Trial-mode stdio shim. Run ONLY with Kinema's Python environment."""
from __future__ import annotations

import argparse
from contextlib import redirect_stdout
import hashlib
import json
import math
import os
from pathlib import Path
import random
import sys
import time
import traceback

ROOT = Path(__file__).resolve().parents[2]
KINEMA = ROOT / 'third_party/kinema/kinema-modules'
DEFAULT_SPEC = KINEMA / '01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml'


def resolve(path):
    p = Path(path).expanduser()
    if p.is_absolute():
        return p.resolve()
    # Suite paths are repo relative; rlkit run paths are Kinema relative.
    return ((ROOT / p) if (ROOT / p).exists() else (KINEMA / p)).resolve()


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Shim:
    def __init__(self, task_spec, run_dir, script=None, script_mode='full'):
        self.default_script, self.default_script_mode = script, script_mode
        import mujoco
        import numpy as np
        import torch
        self.mujoco, self.np, self.torch = mujoco, np, torch
        torch.set_num_threads(1)
        torch.use_deterministic_algorithms(True)
        self.default_spec, self.default_run = task_spec, run_dir
        self.policies = {}

    def policy(self, spec, run_dir):
        key = (str(spec), str(resolve(run_dir)) if run_dir else None)
        if key in self.policies:
            return self.policies[key]
        import yaml
        meta = dict(sim='kinema', sim_version=self.mujoco.__version__,
                    mujoco_version=self.mujoco.__version__, backend='mujoco_cpu',
                    task_spec_path=str(spec), task_spec_sha256=sha256(spec),
                    policy_checkpoint_path=None, policy_checkpoint_sha256=None,
                    controller='zero_policy', controller_checksum=None,
                    robot=yaml.safe_load(spec.read_text()).get('robot', 'unknown'),
                    fixed_dt=float(yaml.safe_load(spec.read_text()).get('control_dt', .02)))
        net = norm = None
        run = resolve(run_dir) if run_dir else None
        ckpt = None
        if run:
            ckpt = next((run / 'ckpt' / name for name in ('final.pt', 'latest.pt')
                         if (run / 'ckpt' / name).is_file()), None)
        if ckpt is not None and (run / 'args.json').is_file():
            from rlkit.runs import load_run
            # Override the saved spec so the suite's exported task is authoritative.
            digest = sha256(ckpt)
            _, _, net, norm = load_run(str(run), device='cpu', ckpt=ckpt.name,
                                      cfg=['spec=' + json.dumps(str(spec))])
            if sha256(ckpt) != digest:
                raise RuntimeError('checkpoint changed while loading; retry after training finishes')
            meta.update(controller='rlkit_policy', controller_checksum=digest,
                        policy_checkpoint_path=str(ckpt), policy_checkpoint_sha256=digest)
        else:
            meta['policy_fallback_reason'] = ('run_dir absent; using zero_policy' if not run else
                                            f'checkpoint or args.json missing in {run}; using zero_policy')
        self.policies[key] = net, norm, meta
        return self.policies[key]

    def scripted_meta(self, meta, script, script_mode):
        files = {'g1_can_handover': 'g1_can_controller.py', 'g1_dex3_handover': 'g1_dex3_handover.py'}
        if script not in files:
            raise ValueError(f'unknown script {script!r}; supported: {tuple(files)}')
        meta = dict(meta, controller=f'scripted_{script}_{script_mode}',
                    controller_checksum=sha256(Path(__file__).with_name(files[script])),
                    policy_checkpoint_path=None, policy_checkpoint_sha256=None)
        meta.pop('policy_fallback_reason', None)
        return meta

    def hello(self):
        meta = self.policy(resolve(self.default_spec), self.default_run)[2]
        if self.default_script:
            meta = self.scripted_meta(meta, self.default_script, self.default_script_mode)
        return dict(meta, type='hello')

    def run_trial(self, request):
        from taskdef.tasks.registry import make_task
        from warpsim.backends.mujoco_cpu import MujocoCpuBackend
        from warpsim.vecenv import KinemaVecEnv
        torch, np = self.torch, self.np
        task_cfg, seed = request['task'], int(request['seed'])
        random.seed(seed)
        np.random.seed(seed % (2**32))
        torch.manual_seed(seed)
        params = task_cfg.get('params', {})
        spec = resolve(params['task_spec'])
        # Missing run_dir means zero actions, even if hello described a default run.
        net, norm, meta = self.policy(spec, params.get('run_dir'))
        task = make_task('spec', spec=str(spec))
        # params.script selects a hand-written controller instead of a trained policy (no learning).
        script = params.get('script', self.default_script)
        if script is not None:
            script_mode = params.get('script_mode', self.default_script_mode)
            meta = self.scripted_meta(meta, script, script_mode)

        class SingleEpisodeEnv(KinemaVecEnv):
            """Preserve terminal physics and success latches instead of auto-resetting."""
            preserve_terminal = False

            def _reset_ids(self, ids):
                if not self.preserve_terminal:
                    super()._reset_ids(ids)

        backend = MujocoCpuBackend(nthread=1)
        try:
            env = SingleEpisodeEnv(task, backend, 1, seed=seed, stagger=False)
            task.common_step_counter = 10**9
            obs = env.reset()
            env.preserve_terminal = True
            dt = float(backend.model.opt.timestep) * task.decimation
            timeout = float(task_cfg['timeout_s'])
            if not math.isfinite(timeout) or timeout <= 0:
                raise ValueError('timeout_s must be finite and positive')
            limit = min(task.max_episode_steps, max(1, math.ceil(timeout / dt)))
            body_id = self.mujoco.mj_name2id(backend.model, self.mujoco.mjtObj.mjOBJ_BODY, 'hand')
            if body_id < 0:
                body_id = 1 if backend.model.nbody > 1 else 0

            def pose(t):
                state = backend.state()
                xyz = state.xpos[0, body_id].tolist()
                w, x, y, z = state.xquat[0, body_id].tolist()
                yaw = math.atan2(2 * (w*z + x*y), 1 - 2 * (y*y + z*z))
                return [round(t, 8), *xyz, yaw]

            scripted = None
            if script is not None:
                if script == 'g1_dex3_handover':
                    from g1_dex3_handover import G1Dex3Handover
                    scripted = G1Dex3Handover(self.mujoco, backend.model, script_mode)
                else:
                    from g1_can_controller import G1CanHandover
                    scripted = G1CanHandover(self.mujoco, backend.model, script_mode)
            trace = [pose(0)]
            policy_times, step_times = [], []
            success, reason, elapsed = False, 'timeout', 0.0
            with torch.inference_mode():
                for step in range(limit):
                    start = time.perf_counter()
                    if scripted is not None:
                        action = torch.from_numpy(scripted.act(backend.data(0), task.goals['handover'][0].cpu().numpy()))[None]
                    elif net is None:
                        action = torch.zeros((1, task.action_spec.size))
                    else:
                        state = norm(obs['state'])
                        mu = net(state, state, None, obs.get('entities'), obs.get('entity_mask'))[0]
                        action = net.deterministic(mu, obs.get('action_mask'))
                    policy_times.append((time.perf_counter() - start) * 1000)
                    start = time.perf_counter()
                    obs, _, terminated, truncated, info = env.step(action)
                    step_times.append((time.perf_counter() - start) * 1000)
                    elapsed = (step + 1) * dt
                    success = bool(task.episode_metrics(torch.tensor([0])).get('success', torch.tensor([False]))[0])
                    if bool(info['nan'][0]):
                        success, reason = False, 'crash'
                        break
                    if elapsed + 1e-9 >= len(trace) * .1:
                        trace.append(pose(elapsed))
                    if success:
                        reason = None
                        break
                    if bool(terminated[0]):
                        reason = 'task_failed'
                        break
                    if bool(truncated[0]):
                        break
            if trace[-1][0] < round(elapsed, 8):
                trace.append(pose(elapsed))
            qpos = backend.state().qpos[0].tolist()
            if not all(math.isfinite(x) for x in qpos):
                raise RuntimeError('non-finite terminal physics state')
            event = dict(t=0.0, type='task_start', **meta,
                         policy_latency_ms_mean=float(np.mean(policy_times)),
                         policy_latency_ms_p95=float(np.percentile(policy_times, 95)),
                         physics_step_ms_mean=float(np.mean(step_times)))
            return dict(type='result', success=success, failure_reason=reason,
                        sim_time_s=round(elapsed, 8),
                        events=[event, dict(t=round(elapsed, 8), type='task_success' if success else reason)],
                        pose_trace=trace, final_state={'qpos': [round(x, 8) for x in qpos]})
        finally:
            if hasattr(backend, 'stepper'):
                backend.close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--task-spec', default=str(DEFAULT_SPEC))
    parser.add_argument('--run-dir', default='runs/reach')
    parser.add_argument('--script', default=None, help='hand-written controller: g1_can_handover or g1_dex3_handover')
    parser.add_argument('--script-mode', default='full')
    args = parser.parse_args()
    # Kinema resolves run config/robot assets relative to its checkout.
    # One scene cache per process (parallel workers composing the same scene into a shared cache race on the
    # file), but fetched robot models (menagerie/, e.g. the G1) are shared: link them in from the base cache.
    if 'SCENE2MJCF_CACHE' not in os.environ:
        base = ROOT / '.codex-logs/tmp/kinema-cache'
        mine = base / 'proc' / str(os.getpid())
        mine.mkdir(parents=True, exist_ok=True)
        shared = base / 'menagerie'
        shared.mkdir(parents=True, exist_ok=True)
        link = mine / 'menagerie'
        if not link.exists():
            link.symlink_to(shared, target_is_directory=True)
        os.environ['SCENE2MJCF_CACHE'] = str(mine)
    os.chdir(KINEMA)
    protocol_out = sys.stdout
    with redirect_stdout(sys.stderr):
        shim = Shim(args.task_spec, args.run_dir, args.script, args.script_mode)
    for line in sys.stdin:
        try:
            request = json.loads(line)
            if request['cmd'] == 'close':
                break
            with redirect_stdout(sys.stderr):
                if request['cmd'] == 'hello':
                    reply = shim.hello()
                elif request['cmd'] == 'run_trial':
                    reply = shim.run_trial(request)
                else:
                    raise ValueError('Kinema supports hello, run_trial, close only')
        except Exception as exc:
            traceback.print_exc(file=sys.stderr)
            reply = dict(type='error', message=f'{type(exc).__name__}: {exc}')
        print(json.dumps(reply, allow_nan=False), file=protocol_out, flush=True)


if __name__ == '__main__':
    main()
