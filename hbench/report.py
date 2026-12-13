"""Portable, self-contained laboratory scorecards."""
from __future__ import annotations

from html import escape
import json
from pathlib import Path
import shlex
from urllib.parse import quote, urlsplit

import yaml

from .stats import summarize

CSS = '''
:root{color-scheme:light}body{background:#f5f4ef;color:#20262a;font:15px Georgia,serif;margin:0}
main{max-width:1120px;margin:36px auto;padding:36px;background:#fff;border-top:5px solid #243b48}
h1{font-size:30px;margin-bottom:8px}h2{font-size:21px;margin-top:32px;border-bottom:1px solid #89969d;padding-bottom:8px}
p{line-height:1.6}.eyebrow{letter-spacing:.14em;text-transform:uppercase;font:12px monospace;color:#52606a}
table{width:100%;border-collapse:collapse;margin:16px 0;font-size:13px}th{text-align:left;background:#eef1f2}
th,td{padding:10px 8px;border-bottom:1px solid #d9dfe1;vertical-align:top}td,code,pre,.number{font-family:ui-monospace,monospace;font-variant-numeric:tabular-nums}
.badge,.tag{display:inline-block;padding:4px 8px;border:1px solid;border-radius:2px;font:12px monospace}
.green{color:#166334;background:#edf8ef}.red{color:#982a27;background:#fff0ee}.grey{color:#596169;background:#f0f1f2}
.tag{color:#735113;background:#fff8e6}pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:12px;background:#f3f5f5;padding:16px}
.scroll{overflow-x:auto}svg{width:100%;height:auto}summary{cursor:pointer;padding:12px 0}footer{border-top:2px solid #243b48;margin-top:36px}a{color:#214e70}
@media(max-width:700px){main{margin:0;padding:18px}th,td{padding:7px}}@media print{main{margin:0;padding:0}details{display:block}}
'''


def _load(run_dir: str | Path):
    root = Path(run_dir)
    records = [json.loads(line) for line in (root/'trials.jsonl').read_text().splitlines() if line.strip()]
    manifest = json.loads((root/'manifest.json').read_text())
    suite = yaml.safe_load((root/'suite.yaml').read_text()) or {}
    return root, records, manifest, summarize(records, suite)


def _rate(task: dict | None) -> str:
    if not task or not task['n']:
        return 'not measured (n=0; Wilson 95% CI [0.0%, 100.0%])'
    return f"{task['success_rate']:.1%} [{task['ci_low']:.1%}, {task['ci_high']:.1%}] (n={task['n']})"


def _md(value) -> str:
    return str(value).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('|', '&#124;').replace('\n', ' ')


def _table(headers, rows) -> tuple[str, str]:
    md = '| ' + ' | '.join(map(_md, headers)) + ' |\n|' + '|'.join('---' for _ in headers) + '|\n'
    md += ''.join('| ' + ' | '.join(map(_md, row)) + ' |\n' for row in rows)
    html = '<div class="scroll"><table><thead><tr>' + ''.join(f'<th>{escape(str(h))}</th>' for h in headers) + '</tr></thead><tbody>'
    html += ''.join('<tr>' + ''.join(f'<td>{escape(str(v))}</td>' for v in row) + '</tr>' for row in rows)
    return md, html + '</tbody></table></div>'


CSS += '.gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:12px}.trace{margin:0}.trace svg{max-width:100%;height:auto}.trace figcaption{font:11px ui-monospace,Menlo,monospace;color:#666}'


def _mini_md(lines) -> str:
    out, in_list = [], False
    for ln in lines:
        t = ln.strip()
        if t.startswith(('- ', '* ')):
            if not in_list:
                out.append('<ul>'); in_list = True
            out.append(f'<li>{escape(t[2:])}</li>'); continue
        if in_list:
            out.append('</ul>'); in_list = False
        if t.startswith('>'):
            out.append(f'<p class="eyebrow">{escape(t.lstrip("> ").strip())}</p>')
        elif t.startswith('#'):
            out.append(f'<h3>{escape(t.lstrip("#").strip())}</h3>')
        elif t:
            out.append(f'<p>{escape(t)}</p>')
    if in_list:
        out.append('</ul>')
    return ''.join(out).replace('**', '').replace('*', '')


def _difficulty_curves(records) -> tuple[str, str]:
    """Success vs each seeded numeric condition (curb height, ramp angle, push force), 4 equal-width bins."""
    from .stats import wilson_interval
    by_task: dict[str, list] = {}
    for r in records:
        if r.get('failure_reason') != 'crash' and r.get('conditions'):
            by_task.setdefault(r['task_id'], []).append(r)
    html, md = [], []
    for task, rs in by_task.items():
        keys = [k for k, v in rs[0]['conditions'].items() if isinstance(v, (int, float)) and not isinstance(v, bool)]
        for key in keys:
            vals = [abs(float(r['conditions'][key])) if key.startswith('push_force') else float(r['conditions'][key])
                    for r in rs if isinstance(r['conditions'].get(key), (int, float))]
            if len(vals) < 8 or max(vals) - min(vals) < 1e-9:
                continue
            lo, hi = min(vals), max(vals)
            w = (hi - lo) / 4
            bins = [[0, 0] for _ in range(4)]
            for r, v in zip(rs, vals):
                i = min(3, int((v - lo) / w))
                bins[i][0] += int(bool(r['success']))
                bins[i][1] += 1
            label = key.replace('push_force_N', 'push force, N (abs)')
            rows, mrows = [], []
            for i, (k, n) in enumerate(bins):
                a, b = lo + i * w, lo + (i + 1) * w
                rng = f'{a:.3g}–{b:.3g}'
                if not n:
                    rows.append(f'<tr><td>{rng}</td><td colspan="2">no trials (n=0)</td></tr>')
                    continue
                cl, ch = wilson_interval(k, n)
                rate = k / n
                rows.append(f'<tr><td>{rng}</td><td><div class="dbar"><span style="width:{rate*100:.1f}%"></span>'
                            f'<i style="left:{cl*100:.1f}%;width:{(ch-cl)*100:.1f}%"></i></div></td>'
                            f'<td class="number">{rate:.0%} [{cl:.0%}, {ch:.0%}] (n={n})</td></tr>')
                mrows.append(f'| {rng} | {rate:.0%} [{cl:.0%}, {ch:.0%}] (n={n}) |')
            html.append(f'<h3>{escape(task)} vs {escape(label)}</h3><table class="dtab"><thead><tr><th>{escape(label)}</th>'
                        f'<th>Success rate</th><th>[Wilson 95% CI] (n)</th></tr></thead><tbody>{"".join(rows)}</tbody></table>')
            md.append(f'### {task} vs {label}\n\n| {label} | success [95% CI] (n) |\n|---|---|\n' + '\n'.join(mrows))
    if not html:
        return '', ''
    intro = ('<h2>Difficulty curves</h2><p>Each trial samples its difficulty from the seed. Success rate per equal-width '
             'bin of the sampled value shows where the controller stops coping. Bars: observed rate; shaded band: Wilson 95% interval.</p>')
    return intro + ''.join(html), '## Difficulty curves\n\n' + '\n\n'.join(md)


CSS += '.dtab td:first-child{white-space:nowrap}.dbar{position:relative;height:14px;background:#eceeef;min-width:160px}.dbar span{position:absolute;left:0;top:0;bottom:0;background:#7a939c}.dbar i{position:absolute;top:5px;height:4px;background:#24343c;opacity:.55}'


def _latency(records, manifest) -> tuple[str, str]:
    """Wall-clock timing per task (not deterministic, never part of verify) + run throughput."""
    by: dict[str, list] = {}
    for r in records:
        if r.get('timing'):
            by.setdefault(r['task_id'], []).append(r['timing'])
    tp = manifest.get('throughput') or {}
    if not by and not tp:
        return '', ''
    rows, mrows = [], []
    def mean(xs):
        return sum(xs) / len(xs) if xs else float('nan')
    for task, ts in by.items():
        for t in ts:
            if 'policy_latency_ms_mean' in t:
                t.setdefault('policy_ms_mean', t['policy_latency_ms_mean'])
                t.setdefault('policy_ms_p99', t.get('policy_latency_ms_p95', 0))
                t.setdefault('physics_ms_mean', t.get('physics_step_ms_mean', float('nan')))
                tick = t['policy_ms_mean'] + t['physics_ms_mean']
                t.setdefault('control_hz_achievable', 1000 / tick if tick else float('nan'))
                t.setdefault('real_time_factor', 20 / tick if tick else float('nan'))
                t.setdefault('control_hz_required', 50.0)
        pol = mean([t['policy_ms_mean'] for t in ts if 'policy_ms_mean' in t])
        p99 = max([t.get('policy_ms_p99', 0) for t in ts] or [0])
        phy = mean([t['physics_ms_mean'] for t in ts if 'physics_ms_mean' in t])
        hz = mean([t['control_hz_achievable'] for t in ts if 'control_hz_achievable' in t])
        req = ts[0].get('control_hz_required', '—')
        rtf = mean([t['real_time_factor'] for t in ts if 'real_time_factor' in t])
        cells = [task, f'{pol:.3f} (p99 max {p99:.3f})', f'{phy:.3f}', f'{hz:,.0f} vs {req} required', f'{rtf:.1f}×', f'n={len(ts)}']
        rows.append('<tr>' + ''.join(f'<td>{escape(str(c))}</td>' for c in cells) + '</tr>')
        mrows.append('| ' + ' | '.join(cells) + ' |')
    head = ['Task', 'Policy ms/tick (mean)', 'Physics ms/tick', 'Control Hz achievable', 'Real-time factor', 'Trials']
    html = ('<h2>Latency and throughput</h2><p>Wall-clock timing on the machine in the manifest, measured per control tick. '
            'Timing varies run to run and is never compared by verify.</p>')
    md = '## Latency and throughput\n\n'
    if rows:
        html += '<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' + ''.join(rows) + '</tbody></table>'
        md += '| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head) + '\n' + '\n'.join(mrows) + '\n\n'
    if tp:
        line = f"Run throughput: {tp.get('trials_per_s')} trials/s with {tp.get('workers')} worker(s), {tp.get('trials')} trials in {tp.get('wall_s')} s."
        html += f'<p class="number">{escape(line)}</p>'
        md += line + '\n'
    return html, md


def _document(title, body):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(title)}</title><style>{CSS}</style></head><body><main>{body}</main></body></html>'


def _badge(verify):
    if not verify or verify.get('badge') == 'not_verified' or not verify.get('checked'):
        return 'not verified', 'grey'
    drifted = verify.get('drifted', [])
    if drifted or verify.get('badge') == 'drifted' or verify.get('reproduced', 0) != verify['checked']:
        count = len({(r.get('task_id'), r.get('trial_index', r.get('seed'))) for r in drifted})
        count = max(count, verify['checked'] - verify.get('reproduced', 0))
        return f"{count} drifted (n={verify['checked']})", 'red'
    return f"{verify['reproduced']}/{verify['checked']} reproduced exactly (n={verify['checked']})", 'green'


def _chart(tasks):
    height = 35 + 52*len(tasks)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 {height}" role="img" aria-label="Task success rates with Wilson 95% confidence intervals">']
    for i, task in enumerate(tasks):
        y = 24 + i*52
        parts.append(f'<text x="0" y="{y}" font-size="13" font-family="monospace">{escape(task["task_id"])}</text>')
        if task['n']:
            x, width = 240, 300
            lo, hi = x+width*task['ci_low'], x+width*task['ci_high']
            parts.extend([f'<rect x="{x}" y="{y-14}" width="{width}" height="18" fill="#edf0f1"/>',
                          f'<rect x="{x}" y="{y-14}" width="{width*task["success_rate"]}" height="18" fill="#78949e"/>',
                          f'<path d="M {lo} {y-5} H {hi} M {lo} {y-11} V {y+1} M {hi} {y-11} V {y+1}" stroke="#162f3b" stroke-width="2" fill="none"/>'])
        parts.append(f'<text x="560" y="{y}" font-family="monospace" font-size="12">{escape(_rate(task))}</text>')
    return ''.join(parts) + '</svg>'


def _score(aggregate):
    n = f"n={aggregate['n_tasks']} measured tasks; n={aggregate['n_trials']} trials; n={aggregate['n_tasks_total']} planned tasks"
    if aggregate['score'] is None:
        return f'not measured ({n})'
    return f"{aggregate['score']:.1%} [mean Wilson bounds {aggregate['ci_low']:.1%}, {aggregate['ci_high']:.1%}] ({n})"


def _video_link(path):
    if not path:
        return None
    value = str(path)
    # Keep links local to the artifact, and never emit executable URL schemes.
    if urlsplit(value).scheme or value.startswith('//'):
        return None
    return quote(value, safe='/._-')


def write_report(run_dir: str | Path) -> tuple[Path, Path]:
    root, records, manifest, summary = _load(run_dir)
    verify_path = root/'verify.json'
    badge, color = _badge(json.loads(verify_path.read_text()) if verify_path.exists() else None)
    suite_meta = manifest.get('suite', {})
    suite_name = suite_meta.get('name', 'unknown') if isinstance(suite_meta, dict) else suite_meta
    title = f"Humanoid benchmark — {suite_name}"
    metadata = f"Robot: {manifest.get('robot', 'unknown')} · Controller: {manifest.get('controller', 'unknown')} · Suite: {suite_name} · Run: {manifest.get('run_id', root.name)} · Date: {manifest.get('started_at', 'unknown')}"
    md = [f'# { _md(title)}', _md(metadata), badge, '## Overall score', _score(summary['overall'])]
    html = [f'<p class="eyebrow">HBENCH / laboratory test report</p><h1>{escape(title)}</h1><p>{escape(metadata)}</p><span class="badge {color}">{escape(badge)}</span>', '<h2>Overall score</h2>', f'<p class="number">{escape(_score(summary["overall"]))}</p>']
    note = 'Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).'
    md.append(note)
    html.append(f'<p>{note}</p><h2>Task success rates</h2>' + _chart(summary['tasks']))
    headers = ['Task', 'n', 'Success rate [95% CI]', 'Median time, seconds (IQR)', 'Falls/trial', 'Source', 'Status']
    for category in summary['categories']:
        rows = []
        for task in summary['tasks']:
            if task['category'] != category['category']:
                continue
            n = task['n']
            times = '— (n=0)'
            if task['median_time_s'] is not None:
                q1, q3 = task['iqr_time_s']
                times = f"{task['median_time_s']:.2f} ({q1:.2f}–{q3:.2f}; n={task['n_times']})"
            falls = f"{task['falls_mean']:.2f} (n={n})" if n else '— (n=0)'
            rows.append([task['task_id'], f'n={n}', _rate(task), times, falls, task['source'], 'provisional' if task['provisional'] else 'specified'])
        m, h = _table(headers, rows)
        md += [f"## {_md(category['category'])}", _score(category), m]
        html += [f"<h2>{escape(category['category'])}</h2><p class=\"number\">{escape(_score(category))}</p>", h]
    failure_rows = [[reason, f"{count} (n={summary['overall']['n_trials']} trials)"] for reason, count in summary['failures'].items()]
    m, h = _table(['Failure reason', 'Count'], failure_rows)
    md += ['## Failure breakdown', m if failure_rows else f"No failures (n={len(records)} trials)."]
    html += ['<h2>Failure breakdown</h2>', h if failure_rows else f'<p>No failures (n={len(records)} trials).</p>']
    # Inline failure gallery: embed up to 8 failed-trial trace SVGs so the HTML stays self-contained.
    failed = [r for r in records if not r.get('success') and str(r.get('video_path') or '').endswith('.svg')]
    tiles = []
    for r in failed[:8]:
        svg_path = root / str(r['video_path'])
        if svg_path.is_file() and svg_path.resolve().is_relative_to(root.resolve()):
            tiles.append(f'<figure class="trace">{svg_path.read_text(encoding="utf-8")}<figcaption>seed {r.get("seed")} · hash {str(r.get("state_hash", ""))[:12]}</figcaption></figure>')
    if tiles:
        html += [f'<h2>Failure gallery</h2><p>Top-down root trace of failed trials (showing {len(tiles)} of n={len(failed)} failures). Dot replays the trial.</p><div class="gallery">{"".join(tiles)}</div>']
        md += [f'## Failure gallery\n\n{len(failed)} failed trials have trace SVGs in `videos/`.']
    lh, lm = _latency(records, manifest)
    if lh:
        html += [lh]
        md += [lm]
    dh, dm = _difficulty_curves(records)
    if dh:
        html += [dh]
        md += [dm]
    vids = [r for r in records if str(r.get('video_path') or '').endswith('.mp4') and (root / str(r['video_path'])).is_file()]
    if vids:
        fails = [r for r in vids if not r.get('success')][:6]
        passes = [r for r in vids if r.get('success')][:2]
        tiles = ''.join(
            f'<figure class="trace"><video src="{escape(_video_link(r["video_path"]), quote=True)}" controls muted loop playsinline preload="metadata" width="480"></video>'
            f'<figcaption>{escape(r["task_id"])} · seed {r.get("seed")} · {"PASS" if r.get("success") else "FAIL: " + escape(str(r.get("failure_reason")))}</figcaption></figure>'
            for r in fails + passes)
        html += [f'<h2>Trial videos</h2><p>Sim recordings next to this file in videos/ (showing {len(fails)} failures and {len(passes)} passes of n={len(vids)} recorded trials).</p><div class="gallery">{tiles}</div>']
    analysis = root / 'analysis.md'
    if analysis.is_file():
        text = analysis.read_text(encoding='utf-8')
        model = text.split('model: ', 1)[1].split(' ', 1)[0] if 'model: ' in text else 'LLM'
        body_lines = [ln for ln in text.splitlines() if not ln.startswith('<!--')]
        html += [f'<h2>Analysis</h2><p class="eyebrow">LLM-written by {escape(model)} via Nebius AI Studio from the summary statistics above. Not a measurement; the tables are the result.</p><div class="analysis">{_mini_md(body_lines)}</div>']
        md += ['## Analysis (LLM-written, not a measurement)', '\n'.join(body_lines)]
    trial_rows = [[r['task_id'], r.get('seed', '—'), str(bool(r['success'])).lower(), r.get('failure_reason') or '—', f"{r['sim_time_s']:.2f} (n=1)", str(r.get('state_hash', ''))[:12], r.get('video_path') or '—'] for r in records]
    m, h = _table(['Task', 'Seed (n=1/trial)', 'Success (n=1)', 'Reason', 'Time, seconds', 'State hash', 'Video'], trial_rows)
    # Replace only escaped video cells with safe, relative anchors.
    for path in dict.fromkeys(r.get('video_path') for r in records if r.get('video_path')):
        href = _video_link(path)
        if href:
            h = h.replace(f'<td>{escape(path)}</td>', f'<td><a href="{escape(href, quote=True)}">{escape(path)}</a></td>')
            m = m.replace(_md(path), f'[{_md(path)}]({href})')
    md += [f'<details><summary>Per-trial observations (n={len(records)})</summary>\n\n{m}\n</details>']
    html += [f'<details><summary>Per-trial observations (n={len(records)})</summary>{h}</details>']
    command = manifest.get('command', 'not recorded')
    if isinstance(command, list):
        command = shlex.join(str(arg) for arg in command)
    manifest_json = json.dumps(manifest, indent=2, ensure_ascii=False)
    md += ['## Regenerate', f'```sh\n{command}\n```', f'<details><summary>Full manifest JSON</summary>\n\n```json\n{manifest_json}\n```\n</details>']
    html += [f'<footer><h2>Regenerate</h2><pre>{escape(command)}</pre><details><summary>Full manifest JSON</summary><pre>{escape(manifest_json)}</pre></details></footer>']
    md_path, html_path = root/'scorecard.md', root/'scorecard.html'
    md_path.write_text('\n\n'.join(md)+'\n', encoding='utf-8')
    html_path.write_text(_document(title, ''.join(html)), encoding='utf-8')
    return md_path, html_path
