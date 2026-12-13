"""Side-by-side comparisons of measured task success rates."""
from __future__ import annotations

from html import escape
from pathlib import Path

from .power import _paired, fisher_exact_p, mcnemar_exact_p
from .report import _document, _load, _rate, _table


def _time(t) -> str:
    if not t or t.get('median_time_s') is None:
        return '— (n=0)'
    return f"{t['median_time_s']:.2f} (n={t.get('n_times', 0)})"


def _falls(t) -> str:
    if not t or not t.get('n'):
        return '— (n=0)'
    return f"{t['falls_mean']:.2f} (n={t['n']})"


def compare_runs(run_a: str | Path, run_b: str | Path, out: str | Path | None = None) -> Path:
    a_root, _, a_manifest, a_summary = _load(run_a)
    b_root, _, b_manifest, b_summary = _load(run_b)
    a_id = str(a_manifest.get('run_id', a_root.name))
    b_id = str(b_manifest.get('run_id', b_root.name))
    # Run IDs normally contain only suite/adapter names and a timestamp.
    safe_id = b_id.replace('/', '_').replace('\\', '_')
    target = Path(out) if out is not None else a_root/f'compare_{safe_id}'
    target.mkdir(parents=True, exist_ok=True)
    a_tasks = {t['task_id']: t for t in a_summary['tasks']}
    b_tasks = {t['task_id']: t for t in b_summary['tasks']}
    paired = _paired(a_root, b_root)
    rows = []
    for task_id in dict.fromkeys([*a_tasks, *b_tasks]):
        a, b = a_tasks.get(task_id), b_tasks.get(task_id)
        difference, flag = 'not measured', 'not comparable'
        if a and b and a['n'] and b['n']:
            difference = f"{100*(b['success_rate']-a['success_rate']):+.1f} pp (n={a['n']} A; n={b['n']} B)"
            flag = 'non-overlapping intervals' if a['ci_high'] < b['ci_low'] or b['ci_high'] < a['ci_low'] else 'overlapping intervals'
        provisional = any(t and t['provisional'] for t in (a, b))
        pairs, only_a, only_b = paired.get(task_id, (0, 0, 0))
        mc = (f'p={mcnemar_exact_p(only_a, only_b):.3g} ({pairs} pairs: {only_a} A-only, {only_b} B-only)' if pairs else 'no shared seeds')
        fz = f"p={fisher_exact_p(a['successes'], a['n'], b['successes'], b['n']):.3g}" if a and b and a['n'] and b['n'] else '—'
        rows.append([task_id + (' (provisional)' if provisional else ''), _rate(a), _rate(b), difference, flag, mc, fz, _time(a), _time(b), _falls(a), _falls(b)])
    md_table, html_table = _table(['Task', f'A: {a_id} [95% CI]', f'B: {b_id} [95% CI]', 'Difference B − A', 'Interval check', 'Paired by seed: exact McNemar', 'Unpaired: Fisher exact',
                                   'A median time, s', 'B median time, s', 'A falls/trial', 'B falls/trial'], rows)
    note = 'Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.'
    title = f'Run comparison: {a_id} vs {b_id}'
    (target/'compare.md').write_text(f'# {escape(title)}\n\n{note}\n\n{md_table}', encoding='utf-8')
    (target/'compare.html').write_text(_document(title, f'<p class="eyebrow">HBENCH / comparative test report</p><h1>{escape(title)}</h1><p>{note}</p>{html_table}'), encoding='utf-8')
    return target
