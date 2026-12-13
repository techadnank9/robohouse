import json
import time
from types import SimpleNamespace
import pytest
from hbench.types import TaskConfig
from hbench.adapters.unity import UnityAdapter, HBenchChannel, CHANNEL_UUID


class FakeChannel:
    def __init__(self):
        self.messages = []
        self.sent = []
    def send(self, message):
        self.sent.append(message)


def adapter(mode='trial'):
    a = UnityAdapter.__new__(UnityAdapter)
    a.channel = FakeChannel()
    a.mode = mode
    a.capture_video = False
    a.video_dir = None
    a.build_path = None
    a.wall_timeout_s = 1
    a._deadline = None
    a._raw = None
    a._hello = {}
    a._step = None
    a._started = False
    a._broken = False
    a._frames = None
    a.env = SimpleNamespace(reset=lambda: None, step=lambda: None, behavior_specs={})
    return a


def task():
    return TaskConfig('walk', 'mobility', 'Walk', 2, 'goal', 'workshop scene')


def result_message():
    return dict(type='result', success=True, failure_reason=None, sim_time_s=1.2,
                events=[dict(t=0, type='task_start')], pose_trace=[[0, 0, 1, 0, 0]],
                final_state={'robot': [0, 1, 0]}, distance_m=2)


def test_parse_hello_step_result():
    a = adapter()
    a.channel.messages.extend([dict(type='hello', unity_version='6000', fixed_dt=.02),
                               dict(type='step', t=.4, torso_h=1.1), result_message()])
    assert a.done()
    assert a.result().distance_m == 2
    assert a.result().falls == 0
    assert a.info()['unity_version'] == '6000'
    assert a._step.sim_time_s == .4


def test_reset_and_single_trial_command():
    a = adapter()
    a.reset(task(), 7)
    assert a.channel.sent[0]['cmd'] == 'reset'
    assert a.channel.sent[0]['seed'] == 7
    a.step()
    a.step()
    assert [m['cmd'] for m in a.channel.sent] == ['reset', 'run_trial']
    assert not a.done()


def test_step_mode_and_zero_actions():
    a = adapter('step')
    actions = []
    a.env.behavior_specs = {'pump': SimpleNamespace(action_spec=SimpleNamespace(empty_action=lambda n: ('zeros', n)))}
    a.env.get_steps = lambda name: ([1, 2], [])
    a.env.set_actions = lambda name, value: actions.append((name, value))
    a.reset(task(), 2)
    a.step()
    assert a.channel.sent[-1] == {'cmd': 'step'}
    assert actions == [('pump', ('zeros', 2))]


def test_timeout_and_premature_result():
    a = adapter()
    with pytest.raises(RuntimeError):
        a.result()
    a._deadline = time.monotonic() - 1
    with pytest.raises(TimeoutError):
        a.step()


def test_blocking_transport_is_bounded():
    a = adapter()
    a.wall_timeout_s = .02
    a.env.reset = lambda: time.sleep(.2)
    with pytest.raises(TimeoutError):
        a.reset(task(), 1)
    assert a._broken


def test_build_hash(tmp_path):
    a = adapter()
    binary = tmp_path / 'Unity.x86_64'
    binary.write_bytes(b'abc')
    a.build_path = str(binary)
    assert a.info()['build_sha256'] == 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'


def test_real_channel_json():
    pytest.importorskip('mlagents_envs')
    from mlagents_envs.side_channel.side_channel import IncomingMessage
    from mlagents_envs.side_channel.outgoing_message import OutgoingMessage
    channel = HBenchChannel()
    msg = OutgoingMessage()
    msg.write_string(json.dumps(result_message()))
    channel.on_message_received(IncomingMessage(msg.buffer))
    assert channel.messages[0]['type'] == 'result'
    assert str(channel.channel_id) == str(CHANNEL_UUID)


def test_error_message_becomes_crash_exception():
    a = adapter()
    a.channel.messages.append({'type': 'error', 'message': 'Missing controller hook'})
    with pytest.raises(RuntimeError, match='Missing controller hook'):
        a.done()


def test_reset_discards_previous_result():
    a = adapter()
    a.channel.messages.append(result_message())
    assert a.done()
    a.reset(task(), 9)
    assert not a.done()


def test_video_encoder_without_ffmpeg(tmp_path, monkeypatch):
    from hbench.adapters.unity import stitch_video
    monkeypatch.setattr('hbench.adapters.unity.shutil.which', lambda name: None)
    assert stitch_video(tmp_path) is None


def test_video_encoder_arguments(tmp_path, monkeypatch):
    from hbench.adapters.unity import stitch_video
    (tmp_path / 'frame_000000.png').write_bytes(b'fake frame')
    calls = []
    monkeypatch.setattr('hbench.adapters.unity.shutil.which', lambda name: '/usr/bin/ffmpeg')
    monkeypatch.setattr('hbench.adapters.unity.subprocess.run', lambda args, **kw: calls.append((args, kw)))
    output = tmp_path / 'movie.mp4'
    assert stitch_video(tmp_path, output, fps=20) == str(output)
    assert calls[0][0][:4] == ['/usr/bin/ffmpeg', '-y', '-framerate', '20']
    assert calls[0][1]['check'] is True


def test_missing_dependency_has_install_hint(monkeypatch):
    import builtins
    real_import = builtins.__import__
    def importing(name, *args, **kwargs):
        if name.startswith('mlagents_envs'):
            raise ImportError('not installed')
        return real_import(name, *args, **kwargs)
    monkeypatch.setattr(builtins, '__import__', importing)
    with pytest.raises(ImportError, match='pip install mlagents-envs'):
        UnityAdapter()
