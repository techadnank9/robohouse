"""Portable leaderboards: each run remains a separate, traceable observation."""
from __future__ import annotations

from collections import defaultdict
from html import escape
import json
import os
from pathlib import Path
import shlex
from urllib.parse import quote

from .report import _badge, _document, _md, _table
from .stats import wilson_interval


def _tasks(root):
    tasks = {}
    for line in (root/'trials.jsonl').read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        task = tasks.setdefault(r['task_id'], {'n': 0, 'successes': 0, 'provisional': False})
        task['n'] += 1
        task['successes'] += bool(r['success'])
        task['provisional'] |= r.get('provisional', True)
    for task in tasks.values():
        task['rate'] = task['successes']/task['n']
        task['ci'] = wilson_interval(task['successes'], task['n'])
    return tasks


def _stability(leader, runner_up):
    if leader.keys() != runner_up.keys() or not leader:
        return 'unknown (different or empty task sets)'
    if any(max(leader[t]['ci'][0], runner_up[t]['ci'][0]) <=
           min(leader[t]['ci'][1], runner_up[t]['ci'][1]) for t in leader):
        return 'no (intervals overlap)'
    return 'yes (no task intervals overlap)'


def _hash(manifest, kind):
    for source in (manifest, manifest.get('adapter', {}), manifest.get('controller', {})):
        if isinstance(source, dict):
            for key in (f'{kind}_sha256', f'{kind}_hash', f'{kind}_sha'):
                if source.get(key):
                    return str(source[key])[:12]
    return 'not recorded'


def build_leaderboard(root_dirs: list[Path], out: Path) -> tuple[Path, Path]:
    """Scan roots recursively, deduplicate paths, and write Markdown + HTML.

    Group by suite name and rank runs by unweighted mean measured task rate.
    Runs are never pooled across controllers, robots, builds, or trial counts.
    """
    out = Path(out)
    runs = set()
    for root in map(Path, root_dirs):
        candidates = [root] + [p.parent for p in root.rglob('manifest.json')]
        for candidate in candidates:
            if (candidate/'manifest.json').is_file() and (candidate/'trials.jsonl').is_file():
                runs.add(candidate.resolve())
    groups = defaultdict(list)
    for root in sorted(runs):
        manifest = json.loads((root/'manifest.json').read_text())
        suite = manifest.get('suite', {})
        name = suite.get('name', 'unknown') if isinstance(suite, dict) else str(suite)
        tasks = _tasks(root)
        score = sum(t['rate'] for t in tasks.values())/len(tasks) if tasks else None
        groups[name].append((root, manifest, tasks, score))
    title = 'Humanoid benchmark leaderboard'
    note = ('Scores are unweighted means of measured task success rates; unrun tasks are excluded. '
            'Task brackets are Wilson 95% CIs. Each row is one run. Suite names may hide different '
            'versions or task coverage; inspect scorecards before comparing. '
            'rank-stable? describes only the leader versus the runner-up: no if any task intervals '
            'overlap, yes if none overlap, unknown for different task sets. This is not a significance '
            'test or a guarantee of rank stability; other rows are not assessed.')
    md = [f'# {title}', note]
    html = [f'<p class="eyebrow">HBENCH / laboratory test report</p><h1>{title}</h1><p>{note}</p>']
    for suite, entries in sorted(groups.items()):
        entries.sort(key=lambda e: (e[3] is None, -(e[3] or 0), str(e[0])))
        task_ids = sorted({t for _, _, tasks, _ in entries for t in tasks})
        stable = _stability(entries[0][2], entries[1][2]) if len(entries) > 1 else 'not assessed (single run)'
        headers = ['Rank', 'Controller / robot', 'Overall score', 'Verify', 'Sim / adapter',
                   'Model / build hash', 'n trials', 'Date', 'rank-stable?', *task_ids, 'Run scorecard']
        rows, links, badges = [], [], []
        for rank, (root, manifest, tasks, score) in enumerate(entries, 1):
            ad = manifest.get('adapter', {})
            adapter = ad.get('name', 'unknown') if isinstance(ad, dict) else str(ad)
            sim = ad.get('simulator', ad.get('sim', adapter)) if isinstance(ad, dict) else adapter
            verify = root/'verify.json'
            badge, color = _badge(json.loads(verify.read_text()) if verify.exists() else None)
            badges.append((badge, color))
            href = quote(Path(os.path.relpath(root/'scorecard.html', out.resolve())).as_posix(), safe='/._-')
            links.append(href)
            row = [str(rank), f"{manifest.get('controller', 'unknown')} / {manifest.get('robot', 'unknown')}",
                   f'{score:.1%}' if score is not None else 'not measured', badge, f'{sim} / {adapter}',
                   f"{_hash(manifest, 'model')} / {_hash(manifest, 'build')}",
                   str(sum(t['n'] for t in tasks.values())), manifest.get('started_at', 'unknown'),
                   stable if rank == 1 else 'not assessed']
            for task_id in task_ids:
                t = tasks.get(task_id)
                if t:
                    lo, hi = t['ci']
                    row.append(f"{t['rate']:.1%} [{lo:.1%}, {hi:.1%}] (n={t['n']})" + (' provisional' if t['provisional'] else ''))
                else:
                    row.append('not measured (n=0; CI [0%, 100%])')
            rows.append(row + [href])
        m, h = _table(headers, rows)
        for href in links:
            h = h.replace(f'<td>{escape(href)}</td>', f'<td><a href="{escape(href, quote=True)}">scorecard</a></td>')
            m = m.replace(f'| {href} |', f'| [scorecard]({href}) |')
        for badge, color in set(badges):
            h = h.replace(f'<td>{escape(badge)}</td>', f'<td><span class="badge {color}">{escape(badge)}</span></td>')
        md += [f'## {_md(suite)}', m]
        html += [f'<h2>{escape(suite)}</h2>', h]
    if not groups:
        md.append('No runs found.')
        html.append('<p>No runs found.</p>')
    command = shlex.join(['hbench', 'leaderboard', *map(str, root_dirs), '--out', str(out)])
    md += ['## Regenerate', f'```sh\n{command}\n```', 'Manifests and trial provenance are available through each run scorecard.']
    html.append(f'<footer><h2>Regenerate</h2><pre>{escape(command)}</pre><p>Manifests and trial provenance are available through each run scorecard.</p></footer>')
    out.mkdir(parents=True, exist_ok=True)
    md_path, html_path = out/'leaderboard.md', out/'leaderboard.html'
    md_path.write_text('\n\n'.join(md)+'\n', encoding='utf-8')
    html_path.write_text(_document(title, ''.join(html)), encoding='utf-8')
    return md_path, html_path
