import json
import pytest
import yaml
from hbench.report import write_report
from hbench.compare import compare_runs


def make_run(path, successes=8, n=10):
    path.mkdir()
    manifest = {'run_id': path.name, 'robot': '<Robot>', 'controller': 'baseline', 'suite': {'name': 'lab'}, 'started_at': '2026-12-13', 'command': ['hbench', 'run', '--suite', 'a b.yaml']}
    (path / 'manifest.json').write_text(json.dumps(manifest))
    suite = {'suite': 'lab', 'tasks': [{'id': 'walk', 'category': 'mobility', 'source': 'workshop scene', 'provisional': True}]}
    (path / 'suite.yaml').write_text(yaml.safe_dump(suite))
    records = [dict(task_id='walk', category='mobility', seed=i, success=i < successes, failure_reason=None if i < successes else 'fall', sim_time_s=i+1, falls=int(i >= successes), state_hash='abcdef0123456789', video_path='videos/walk.mp4' if i == 0 else None) for i in range(n)]
    (path / 'trials.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in records))
    return path


@pytest.mark.parametrize('verify,badge', [(None, 'not verified'), ({'checked': 10, 'reproduced': 10, 'drifted': [], 'badge': 'reproduced'}, '10/10 reproduced exactly'), ({'checked': 10, 'reproduced': 9, 'drifted': [{'task_id': 'walk', 'trial_index': 0}, {'task_id': 'walk', 'trial_index': 0}], 'badge': 'drifted'}, '1 drifted')])
def test_report(tmp_path, verify, badge):
    run = make_run(tmp_path / 'run')
    if verify:
        (run / 'verify.json').write_text(json.dumps(verify))
    md, html = write_report(run)
    for content in [md.read_text(), html.read_text()]:
        for value in [badge, '80.0%', '49.0%', '94.3%', 'n=10', 'provisional', 'workshop scene', 'abcdef012345', 'videos/walk.mp4', 'fall']:
            assert value in content
    page = html.read_text()
    assert '<svg' in page and '<details' in page and '<style>' in page
    assert '&lt;Robot&gt;' in page and '<Robot>' not in page
    assert '<script' not in page and '<link' not in page
    assert "hbench run --suite 'a b.yaml'" in md.read_text()


def test_compare(tmp_path):
    a = make_run(tmp_path / 'a', 0, 20)
    b = make_run(tmp_path / 'b', 20, 20)
    out = compare_runs(a, b)
    assert out == a / 'compare_b'
    for filename in ['compare.md', 'compare.html']:
        content = (out / filename).read_text()
        assert 'non-overlapping' in content
        assert '+100.0 pp' in content
        assert 'n=20' in content
    assert compare_runs(a, b, tmp_path / 'custom') == tmp_path / 'custom'


def test_empty_report(tmp_path):
    run = make_run(tmp_path / 'empty', 0, 0)
    md, html = write_report(run)
    assert 'not measured' in md.read_text()
    assert 'n=0' in html.read_text()


def test_compare_missing_task_and_overlapping_intervals(tmp_path):
    a = make_run(tmp_path / 'a')
    b = make_run(tmp_path / 'b')
    suite_path = b / 'suite.yaml'
    suite = yaml.safe_load(suite_path.read_text())
    suite['tasks'].append({'id': 'unrun', 'category': 'mobility', 'provisional': True})
    suite_path.write_text(yaml.safe_dump(suite))
    target = compare_runs(a, b)
    content = (target / 'compare.md').read_text()
    assert '+0.0 pp' in content
    assert 'overlapping intervals' in content
    assert 'non-overlapping intervals' not in content
    assert 'unrun' in content and 'not comparable' in content


def test_report_escapes_untrusted_text_and_rejects_executable_video(tmp_path):
    run = make_run(tmp_path / 'run')
    path = run / 'trials.jsonl'
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    rows[0]['video_path'] = 'javascript:alert(1)'
    rows[0]['failure_reason'] = '<script>alert(1)</script>'
    path.write_text('\n'.join(json.dumps(r) for r in rows))
    _, html = write_report(run)
    content = html.read_text()
    assert '<script>' not in content
    assert 'href="javascript:' not in content
    assert '&lt;script&gt;' in content
