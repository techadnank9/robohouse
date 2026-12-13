import json
import shlex
import socket
import sys
import threading
from dataclasses import asdict
from pathlib import Path

import pytest

from hbench.adapters import get_adapter
from hbench.adapters.mock import MockAdapter
from hbench.runner import run_trial
from hbench.types import TaskConfig

ROOT = Path(__file__).resolve().parents[1]
CMD = shlex.join([sys.executable, str(ROOT / 'examples/process_shim/mock_shim.py')])
TASK = TaskConfig('walk_flat', 'mobility', 'flat', 1.0, 'goal', 'workshop scene')


@pytest.mark.parametrize('mode', ['trial', 'step'])
def test_stdio_matches_mock(mode, tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    adapter = get_adapter('process', cmd=CMD, mode=mode)
    try:
        info = adapter.info()
        assert info['robot'] == 'mock-humanoid'
        assert info['adapter_kwargs']['cmd'] == CMD
        for seed in [0, 42, 12345]:
            direct = run_trial(MockAdapter(), TASK, seed, 0, 'test')
            remote = run_trial(adapter, TASK, seed, 0, 'test')
            assert remote.failure_reason != 'crash'
            assert remote.state_hash == direct.state_hash
            assert remote.sim_time_s == direct.sim_time_s
        rebuilt = get_adapter('process', **info['adapter_kwargs'])
        rebuilt.close()
    finally:
        adapter.close()
        adapter.close()
    assert (tmp_path / '.hbench-process.log').exists()


def test_timeout(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    from hbench.adapters.process import ProcessAdapter
    cmd = shlex.join([sys.executable, '-c', 'import time; time.sleep(30)'])
    adapter = ProcessAdapter(cmd=cmd, timeout_s=0.1)
    try:
        with pytest.raises(TimeoutError):
            adapter.reset(TASK, 0)
    finally:
        adapter.close()


def test_tcp():
    from hbench.adapters.process import ProcessAdapter
    errors = []
    listener = socket.socket()
    try:
        listener.bind(('127.0.0.1', 0))
    except PermissionError:
        listener.close()
        pytest.skip('sandbox prohibits binding TCP listeners')
    listener.listen()
    listener.settimeout(5)

    def serve():
        try:
            with listener, listener.accept()[0] as conn, conn.makefile('rwb') as f:
                sim = MockAdapter()
                for line in f:
                    req = json.loads(line)
                    if req['cmd'] == 'close':
                        return
                    if req['cmd'] == 'hello':
                        reply = dict(sim.info(), type='hello')
                    else:
                        sim.reset(TaskConfig(**req['task']), req['seed'])
                        while not sim.done():
                            sim.step()
                        reply = dict(asdict(sim.result()), type='result')
                    # Exercise split packets, including a newline in a later packet.
                    data = json.dumps(reply).encode()
                    conn.sendall(data[:5])
                    conn.sendall(data[5:] + b'\n')
        except Exception as exc:
            errors.append(exc)

    thread = threading.Thread(target=serve, daemon=True)
    thread.start()
    adapter = ProcessAdapter(host='127.0.0.1', port=listener.getsockname()[1])
    try:
        for seed in [4, 17]:
            remote = run_trial(adapter, TASK, seed, 0, 'test')
            assert remote.failure_reason != 'crash'
            assert remote.state_hash == run_trial(MockAdapter(), TASK, seed, 0, 'test').state_hash
    finally:
        adapter.close()
    thread.join(5)
    assert not thread.is_alive()
    assert not errors


def test_tcp_transport_socketpair(monkeypatch):
    from hbench.adapters.process import ProcessAdapter
    client, server = socket.socketpair()
    monkeypatch.setattr(socket, 'create_connection', lambda *a, **kw: client)
    def serve():
        with server, server.makefile('rb') as reader:
            for line in reader:
                req = json.loads(line)
                if req['cmd'] == 'close':
                    break
                if req['cmd'] == 'hello':
                    reply = dict(MockAdapter().info(), type='hello')
                else:
                    sim = MockAdapter()
                    sim.reset(TaskConfig(**req['task']), req['seed'])
                    while not sim.done():
                        sim.step()
                    reply = dict(asdict(sim.result()), type='result')
                server.sendall(json.dumps(reply).encode() + b'\n')
    thread = threading.Thread(target=serve, daemon=True)
    thread.start()
    adapter = ProcessAdapter(host='localhost', port=7777)
    try:
        actual = run_trial(adapter, TASK, 42, 0, 'test')
        assert actual.failure_reason != 'crash'
        assert actual.state_hash == run_trial(MockAdapter(), TASK, 42, 0, 'test').state_hash
    finally:
        adapter.close()
    thread.join(5)
    assert not thread.is_alive()


@pytest.mark.parametrize('behavior,exception', [
    ("import time; time.sleep(30)", TimeoutError),
    ("print('{\"type\":\"error\",\"message\":\"sim failed\"}', flush=True)", RuntimeError),
    ("print('not json', flush=True)", ValueError),
])
def test_trial_errors_after_handshake(behavior, exception, tmp_path, monkeypatch):
    from hbench.adapters.process import ProcessAdapter
    monkeypatch.chdir(tmp_path)
    code = (
        "import sys\n"
        "input()\n"
        "print('diagnostic only', file=sys.stderr, flush=True)\n"
        "print('{\"type\":\"hello\",\"sim\":\"test\"}', flush=True)\n"
        "input()\n" + behavior + '\n'
    )
    adapter = ProcessAdapter(cmd=shlex.join([sys.executable, '-c', code]), timeout_s=0.3)
    try:
        assert adapter.info()['sim'] == 'test'
        with pytest.raises(exception):
            adapter.reset(TASK, 42)
        assert adapter._proc is None            # crashed child was terminated and released
        with pytest.raises(exception):          # next trial respawns the bridge (same fault again here)
            adapter.reset(TASK, 43)
    finally:
        adapter.close()
    assert 'diagnostic only' in (tmp_path / '.hbench-process.log').read_text()
