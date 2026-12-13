import json
from pathlib import Path

from hbench.leaderboard import build_leaderboard


def run(root, name, successes, suite='suite <one>', n=10):
    path = root / name
    path.mkdir(parents=True)
    (path/'manifest.json').write_text(json.dumps({'suite': {'name': suite}, 'controller': name, 'robot': 'G1', 'adapter': {'name': 'mock', 'build_sha256': 'abcdef1234567890'}, 'started_at': '2026-12-13'}))
    (path/'trials.jsonl').write_text('\n'.join(json.dumps({'task_id': 'walk', 'success': i < successes, 'sim_time_s': 1, 'provisional': True}) for i in range(n)))
    return path


def test_leaderboard_ranking_links_badges_and_escaping(tmp_path):
    root = tmp_path/'runs'
    low = run(root, 'low', 2)
    high = run(root, 'high', 8)
    (high/'verify.json').write_text(json.dumps({'badge': 'reproduced', 'checked': 10, 'reproduced': 10, 'drifted': []}))
    run(root, 'other', 9, suite='different')
    out = tmp_path/'board'
    build_leaderboard([root, high], out)
    html = (out/'leaderboard.html').read_text()
    md = (out/'leaderboard.md').read_text()
    assert html.index('high / G1') < html.index('low / G1')
    assert 'suite &lt;one&gt;' in html and 'suite <one>' not in html
    assert '../runs/high/scorecard.html' in html
    assert 'reproduced' in html and 'not verified' in html
    assert 'abcdef123456' in html and 'mock' in html
    assert 'rank-stable?' in html and 'Wilson' in html and 'n=10' in html
    assert md.count('](../runs/high/scorecard.html)') == 1
    assert '<style>' in html and '<script' not in html


def test_overlap_and_empty(tmp_path):
    root = tmp_path/'runs'
    run(root, 'a', 7)
    run(root, 'b', 6)
    out = tmp_path/'board'
    build_leaderboard([root], out)
    assert 'no (intervals overlap)' in (out/'leaderboard.md').read_text()
    build_leaderboard([], out)
    assert 'No runs found' in (out/'leaderboard.html').read_text()


def test_cli(tmp_path):
    from hbench.cli import main
    root = tmp_path/'runs'
    run(root, 'a', 8)
    assert main(['leaderboard', str(root), '--out', str(tmp_path/'out')]) == 0
    assert (tmp_path/'out'/'leaderboard.html').is_file()


def test_separated_intervals_and_missing_tasks(tmp_path):
    root = tmp_path/'runs'
    run(root, 'winner', 100, n=100)
    loser = run(root, 'loser', 0, n=100)
    out = tmp_path/'board'
    build_leaderboard([root], out)
    assert 'yes (no task intervals overlap)' in (out/'leaderboard.md').read_text()
    with (loser/'trials.jsonl').open('a') as f:
        f.write('\n' + json.dumps({'task_id': 'extra', 'success': False}))
    build_leaderboard([root], out)
    assert 'unknown (different or empty task sets)' in (out/'leaderboard.md').read_text()


def test_macro_average_not_pooled(tmp_path):
    root = tmp_path/'runs'
    a = run(root, 'macro', 10, n=10)
    with (a/'trials.jsonl').open('a') as f:
        f.write('\n' + json.dumps({'task_id': 'extra', 'success': False}))
    run(root, 'steady', 6, n=10)
    out = tmp_path/'board'
    build_leaderboard([root], out)
    html = (out/'leaderboard.html').read_text()
    assert html.index('steady / G1') < html.index('macro / G1')
    assert '<td>50.0%</td>' in html
