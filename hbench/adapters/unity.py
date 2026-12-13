"""Optional ML-Agents JSON bridge. No policy or joint control runs in Python."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import queue
import shutil
import subprocess
import threading
import time
from uuid import UUID

from ..types import FAILURE_REASONS, StepInfo, TaskConfig, TrialRaw

CHANNEL_UUID = UUID('9ccfcba2-26b1-4d94-a6ac-97d18095d234')


class HBenchChannel:
    """Lazy factory returning an actual ML-Agents SideChannel instance."""
    def __new__(cls):
        try:
            from mlagents_envs.side_channel.side_channel import SideChannel
            from mlagents_envs.side_channel.outgoing_message import OutgoingMessage
        except ImportError as exc:
            raise ImportError('Unity support requires: pip install mlagents-envs') from exc

        class JsonChannel(SideChannel):
            def __init__(self):
                super().__init__(CHANNEL_UUID)
                self.messages = []

            def on_message_received(self, msg):
                payload = json.loads(msg.read_string())
                if not isinstance(payload, dict):
                    raise ValueError('HBench expected a JSON object')
                self.messages.append(payload)

            def send(self, payload):
                msg = OutgoingMessage()
                msg.write_string(json.dumps(payload, allow_nan=False))
                self.queue_message_to_send(msg)

        return JsonChannel()


def stitch_video(frames: str | Path, output: str | Path | None = None, fps: int = 30) -> str | None:
    """Keep PNGs if ffmpeg is unavailable; return the MP4 path only on success."""
    frames = Path(frames)
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg or not any(frames.glob('frame_*.png')):
        return None
    output = Path(output) if output else frames.with_suffix('.mp4')
    subprocess.run([ffmpeg, '-y', '-framerate', str(fps), '-i',
                    str(frames / 'frame_%06d.png'), '-c:v', 'libx264',
                    '-pix_fmt', 'yuv420p', '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2',
                    str(output)], check=True, capture_output=True, timeout=120)
    return str(output)


class UnityAdapter:
    name = 'unity'

    def __init__(self, build_path: str | None = None, port: int = 5004,
                 no_graphics: bool = True, capture_video: bool = False,
                 video_dir: str | None = None, time_scale: float = 1.0,
                 mode: str = 'trial', wall_timeout_s: float = 120.0):
        if mode not in ('trial', 'step'):
            raise ValueError('mode must be trial or step')
        if not math.isfinite(wall_timeout_s) or wall_timeout_s <= 0:
            raise ValueError('wall_timeout_s must be positive and finite')
        if not math.isfinite(time_scale) or time_scale <= 0:
            raise ValueError('time_scale must be positive and finite')
        try:
            from mlagents_envs.environment import UnityEnvironment
            from mlagents_envs.side_channel.engine_configuration_channel import EngineConfigurationChannel
        except ImportError as exc:
            raise ImportError('Unity support requires: pip install mlagents-envs') from exc
        self.build_path = build_path
        self._kwargs = {'build_path': build_path, 'port': port, 'no_graphics': no_graphics,
                        'capture_video': capture_video, 'video_dir': video_dir, 'time_scale': time_scale,
                        'mode': mode, 'wall_timeout_s': wall_timeout_s}
        self.mode = mode
        self.capture_video = capture_video
        self.video_dir = video_dir
        self.wall_timeout_s = wall_timeout_s
        self._deadline = None
        self._broken = False
        self._raw = None
        self._hello = {}
        self._step = StepInfo(0)
        self._started = False
        self._frames = None
        self.channel = HBenchChannel()
        engine = EngineConfigurationChannel()
        engine.set_configuration_parameters(time_scale=time_scale)
        self.env = UnityEnvironment(file_name=build_path, base_port=port, worker_id=0,
                                    no_graphics=no_graphics and not capture_video,
                                    side_channels=[self.channel, engine], timeout_wait=wall_timeout_s)

    def _call(self, fn):
        # A daemon allows the runner to record a crash even if native transport hangs.
        # Never reuse an environment after timeout: the in-flight call may still exist.
        if self._broken:
            raise RuntimeError('Unity connection timed out; create a new adapter')
        remaining = self.wall_timeout_s if self._deadline is None else self._deadline - time.monotonic()
        if remaining <= 0:
            self._broken = True
            raise TimeoutError('Unity trial wall timeout')
        replies = queue.Queue(maxsize=1)
        def invoke():
            try:
                replies.put((True, fn()))
            except BaseException as exc:
                replies.put((False, exc))
        threading.Thread(target=invoke, daemon=True).start()
        try:
            ok, value = replies.get(timeout=remaining)
        except queue.Empty:
            self._broken = True
            raise TimeoutError('Unity did not answer within wall timeout') from None
        if not ok:
            raise value
        return value

    def _drain(self):
        while self.channel.messages:
            msg = self.channel.messages.pop(0)
            kind = msg.get('type')
            if kind == 'hello':
                self._hello.update({k: v for k, v in msg.items() if k != 'type'})
            elif kind == 'step':
                self._step = StepInfo(float(msg['t']), float(msg.get('torso_h', 0)), msg.get('events', []))
            elif kind == 'error':
                raise RuntimeError(msg.get('message', 'Unity harness error'))
            elif kind == 'result':
                fields = {k: v for k, v in msg.items() if k in TrialRaw.__dataclass_fields__}
                if fields.get('failure_reason') not in (None, *FAILURE_REASONS):
                    fields['failure_reason'] = 'task_failed'
                self._raw = TrialRaw(**fields)

    def reset(self, task: TaskConfig, seed: int) -> None:
        self._drain()
        self._raw = None
        self._step = StepInfo(0)
        self._started = False
        self._deadline = time.monotonic() + self.wall_timeout_s
        self._frames = None
        if self.capture_video:
            import tempfile
            parent = Path(self.video_dir or 'videos').resolve()
            parent.mkdir(parents=True, exist_ok=True)
            self._frames = tempfile.mkdtemp(prefix=f'trial_{seed}_', dir=parent)
        self.channel.send(dict(cmd='reset', scene=task.scene, seed=seed, task_id=task.id,
                               timeout_s=task.timeout_s, success=task.success, params=task.params,
                               capture_video=self.capture_video, video_path=self._frames))
        self._call(self.env.reset)
        self._drain()

    def step(self) -> StepInfo:
        self._drain()
        if self._raw is not None:
            return self._step or StepInfo(self._raw.sim_time_s)
        if self.mode == 'step':
            self.channel.send({'cmd': 'step'})
        elif not self._started:
            self.channel.send({'cmd': 'run_trial'})
            self._started = True
        def advance():
            for name, spec in self.env.behavior_specs.items():
                decisions, _ = self.env.get_steps(name)
                if len(decisions):
                    self.env.set_actions(name, spec.action_spec.empty_action(len(decisions)))
            self.env.step()
        self._call(advance)
        self._drain()
        return self._step or StepInfo(0)

    def done(self) -> bool:
        self._drain()
        return self._raw is not None

    def result(self) -> TrialRaw:
        self._drain()
        if self._raw is None:
            raise RuntimeError('Unity trial has no result yet')
        if self._frames:
            try:
                self._raw.video_path = stitch_video(self._frames)
            except (OSError, subprocess.SubprocessError):
                self._raw.video_path = self._frames  # preserve evidence if encoding fails
            if self._raw.video_path is None:
                self._raw.video_path = self._frames
            self._frames = None
        return self._raw

    def info(self) -> dict:
        self._drain()
        info = dict(self._hello, build_path=self.build_path, mode=self.mode)
        info['adapter_kwargs'] = dict(getattr(self, '_kwargs', {}))
        if self.build_path:
            path = Path(self.build_path)
            files = [path] if path.is_file() else sorted(p for p in path.rglob('*') if p.is_file()) if path.is_dir() else []
            if not files:
                raise FileNotFoundError(f'Unity build not found for hashing: {path}')
            digest = hashlib.sha256()
            for f in files:  # macOS .app and Linux builds are folders: hash every file in order
                if f != path:
                    digest.update(str(f.relative_to(path)).encode())
                with f.open('rb') as binary:
                    for block in iter(lambda: binary.read(1024 * 1024), b''):
                        digest.update(block)
            info['build_sha256'] = digest.hexdigest()
        else:
            info['build_sha256'] = None
            info['build_note'] = 'connected to a running Unity Editor; no build hash'
        return info

    def close(self) -> None:
        self._deadline = None
        if self._broken:
            # Best-effort cleanup without blocking the benchmark on a dead communicator.
            threading.Thread(target=self.env.close, daemon=True).start()
        else:
            self._call(self.env.close)
