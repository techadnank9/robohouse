"""Simulator-neutral newline JSON transport; see docs/PROCESS_PROTOCOL.md."""
from __future__ import annotations

import json
import math
import queue
import shlex
import socket
import subprocess
import threading
from dataclasses import asdict, fields
from typing import Any

from ..types import StepInfo, TaskConfig, TrialRaw


class ProcessAdapter:
    name = "process"

    def __init__(self, cmd: str | None = None, host: str | None = None,
                 port: int | None = None, mode: str = "trial", timeout_s: float = 120.0):
        if bool(cmd) == (host is not None or port is not None):
            raise ValueError("provide either cmd or host and port")
        if not cmd and (not host or port is None):
            raise ValueError("TCP requires host and port")
        if mode not in ("trial", "step"):
            raise ValueError("mode must be trial or step")
        self.timeout_s = float(timeout_s)
        if not math.isfinite(self.timeout_s) or self.timeout_s <= 0:
            raise ValueError("timeout_s must be positive and finite")
        self.mode = mode
        self._kwargs = dict(cmd=cmd, host=host, port=int(port) if port is not None else None,
                            mode=mode, timeout_s=self.timeout_s)
        self._proc = self._sock = self._reader = self._writer = self._log = None
        self._thread = None
        self._messages: queue.Queue = queue.Queue()
        self._hello: dict | None = None
        self._closed = False
        self._done = False
        self._raw: TrialRaw | None = None
        self._last = StepInfo(0.0)

    def _connect(self):
        if self._closed:
            raise RuntimeError("process adapter is closed; create a new adapter")
        if self._writer is not None:
            return
        try:
            if self._kwargs['cmd']:
                self._log = open('.hbench-process.log', 'ab', buffering=0)
                self._proc = subprocess.Popen(shlex.split(self._kwargs['cmd']), stdin=subprocess.PIPE,
                                              stdout=subprocess.PIPE, stderr=self._log, bufsize=0)
                self._reader, self._writer = self._proc.stdout, self._proc.stdin
            else:
                self._sock = socket.create_connection((self._kwargs['host'], self._kwargs['port']),
                                                      timeout=self.timeout_s)
                self._sock.settimeout(None)
                self._reader = self._sock.makefile('rb')
                self._writer = self._sock.makefile('wb', buffering=0)
            self._thread = threading.Thread(target=self._read_lines, daemon=True)
            self._thread.start()
            self._send({'cmd': 'hello'})
            self._hello = self._receive('hello')
        except BaseException:
            self._dispose()
            raise

    def _read_lines(self):
        try:
            while True:
                line = self._reader.readline()
                if not line:
                    raise EOFError('simulator disconnected before replying')
                self._messages.put(line)
        except Exception as exc:
            self._messages.put(exc)

    def _send(self, message):
        data = (json.dumps(message, allow_nan=False) + '\n').encode('utf-8')
        view = memoryview(data)
        while view:
            written = self._writer.write(view)
            if not written:
                raise EOFError('simulator disconnected while sending')
            view = view[written:]
        self._writer.flush()

    def _receive(self, expected):
        try:
            try:
                line = self._messages.get(timeout=self.timeout_s)
            except queue.Empty:
                raise TimeoutError(f'no {expected} reply within {self.timeout_s:g}s') from None
            if isinstance(line, Exception):
                raise line
            message = json.loads(line)
            if not isinstance(message, dict):
                raise ValueError('simulator reply must be a JSON object')
            if message.get('type') == 'error':
                raise RuntimeError(f"simulator: {message.get('message', 'unspecified error')}")
            if message.get('type') not in expected.split('|'):
                raise ValueError(f"expected {expected}, got {message.get('type')!r}")
            return message
        except BaseException:
            # Discard the connection: late replies must never become another trial's result.
            self._dispose()
            raise

    def info(self) -> dict[str, Any]:
        self._connect()
        return {k: v for k, v in self._hello.items() if k != 'type'} | {
            'adapter_kwargs': dict(self._kwargs)}

    def _result_message(self, message):
        names = {f.name for f in fields(TrialRaw)}
        self._raw = TrialRaw(**{k: v for k, v in message.items() if k in names})
        self._done = True
        self._last = StepInfo(self._raw.sim_time_s)

    def _step_message(self, message):
        if message['type'] == 'result':
            self._result_message(message)
            return
        self._last = StepInfo(float(message['t']), float(message.get('torso_h', 0.0)),
                              list(message.get('events', [])))
        self._done = bool(message['done'])
        if self._done:
            last = self._last
            self._result_message(self._receive('result'))
            self._last = last

    def reset(self, task: TaskConfig, seed: int) -> None:
        self._connect()
        self._done, self._raw, self._last = False, None, StepInfo(0.0)
        self._send({'cmd': 'run_trial' if self.mode == 'trial' else 'reset',
                    'task': asdict(task), 'seed': int(seed)})
        if self.mode == 'trial':
            self._result_message(self._receive('result'))
        else:
            self._step_message(self._receive('step|result'))

    def step(self) -> StepInfo:
        if self._closed:
            raise RuntimeError('process adapter is closed')
        if self._writer is None:
            raise RuntimeError('reset must be called before step')
        if not self._done:
            self._send({'cmd': 'step', 'n': 1})
            self._step_message(self._receive('step|result'))
        return self._last

    def done(self) -> bool:
        return self._done

    def result(self) -> TrialRaw:
        if self._raw is None:
            raise RuntimeError('trial has no result yet')
        return self._raw

    def _dispose(self, final: bool = False):
        # final=True only from close(). A crash disposes the connection but not the adapter, so the next
        # reset() respawns the bridge instead of failing every remaining trial.
        self._closed = final
        if self._sock is not None:
            try:
                self._sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
        if self._proc is not None:
            if self._proc.poll() is None:
                self._proc.terminate()
                try:
                    self._proc.wait(timeout=0.5)
                except subprocess.TimeoutExpired:
                    self._proc.kill()
            self._proc.wait()
        if self._thread is not None:
            self._thread.join(timeout=0.5)
        for stream in (self._reader, self._writer, self._sock, self._log):
            if stream is not None:
                try:
                    stream.close()
                except OSError:
                    pass
        self._proc = self._sock = self._reader = self._writer = self._log = self._thread = None
        self._messages = queue.Queue()

    def close(self) -> None:
        if self._closed:
            return
        if self._writer is not None:
            try:
                self._send({'cmd': 'close'})
                if self._proc is not None:
                    self._proc.wait(timeout=0.5)
            except (OSError, ValueError, subprocess.TimeoutExpired):
                pass
        self._dispose(final=True)
