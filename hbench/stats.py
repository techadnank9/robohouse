"""Dependency-free statistics; unmeasured tasks never count as failures."""
from __future__ import annotations

from collections import Counter
import math
import random
from statistics import median


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval; no observations gives the uninformative [0, 1]."""
    if n < 0 or successes < 0 or successes > n or z <= 0:
        raise ValueError('require 0 <= successes <= n and z > 0')
    if not n:
        return 0.0, 1.0
    p = successes / n
    denom = 1 + z*z/n
    center = (p + z*z/(2*n)) / denom
    radius = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / denom
    return max(0.0, center-radius), min(1.0, center+radius)


def _quantile(values: list[float], p: float) -> float:
    """Linearly interpolated quantile of sorted values (inclusive endpoints)."""
    pos = (len(values)-1)*p
    lower = int(pos)
    upper = min(lower+1, len(values)-1)
    return values[lower] + (values[upper]-values[lower])*(pos-lower)


def bootstrap_median_ci(values: list[float], iters: int = 2000, seed: int = 0) -> tuple[float, float] | None:
    """Percentile bootstrap 95% CI, using an isolated deterministic RNG."""
    if not values:
        return None
    if iters < 1:
        raise ValueError('iters must be positive')
    rng = random.Random(seed)
    samples = sorted(median(rng.choices(values, k=len(values))) for _ in range(iters))
    return _quantile(samples, .025), _quantile(samples, .975)


def _aggregate(tasks: list[dict]) -> dict:
    measured = [t for t in tasks if t['n']]
    count = len(measured)
    return {'score': sum(t['success_rate'] for t in measured)/count if count else None,
            'n_tasks': count, 'n_tasks_total': len(tasks), 'n_trials': sum(t['n'] for t in tasks),
            # These are descriptive mean Wilson bounds, not a pooled Wilson CI.
            'ci_low': sum(t['ci_low'] for t in measured)/count if count else None,
            'ci_high': sum(t['ci_high'] for t in measured)/count if count else None}


def summarize(records: list[dict], suite: dict | None = None) -> dict:
    """Macro-average measured task rates; times use successful trials only.

    IQR is [Q1, Q3], with linear interpolation. Empty-task rates and times
    are None. n_tasks counts measured tasks; n_tasks_total includes unrun tasks.
    """
    configs = {t['id']: t for t in (suite or {}).get('tasks', [])}
    grouped: dict[str, list[dict]] = {key: [] for key in configs}
    for record in records:
        grouped.setdefault(record['task_id'], []).append(record)
    tasks = []
    failures: Counter = Counter()
    for task_id, rows in grouped.items():
        config = configs.get(task_id, {})
        first = rows[0] if rows else {}
        n = len(rows)
        successes = sum(bool(r['success']) for r in rows)
        times = sorted(float(r['sim_time_s']) for r in rows if r['success'])
        reasons = Counter(r.get('failure_reason') or 'task_failed' for r in rows if not r['success'])
        failures.update(reasons)
        lo, hi = wilson_interval(successes, n)
        tasks.append(dict(task_id=task_id, category=config.get('category', first.get('category', 'unknown')),
                          provisional=config.get('provisional', first.get('provisional', True)),
                          source=config.get('source', 'not recorded'), n=n, successes=successes,
                          success_rate=successes/n if n else None, ci_low=lo, ci_high=hi,
                          median_time_s=median(times) if times else None,
                          iqr_time_s=[_quantile(times, .25), _quantile(times, .75)] if times else None,
                          time_ci=bootstrap_median_ci(times), n_times=len(times),
                          falls_mean=sum(r.get('falls', 0) for r in rows)/n if n else None,
                          failures=dict(sorted(reasons.items()))))
    categories = [dict(category=c, **_aggregate([t for t in tasks if t['category'] == c]))
                  for c in dict.fromkeys(t['category'] for t in tasks)]
    return {'tasks': tasks, 'categories': categories, 'overall': _aggregate(tasks),
            'failures': dict(sorted(failures.items()))}
