"""Standard-library precision planning and independent-binomial comparisons."""
from __future__ import annotations

import json
import math
from pathlib import Path
from statistics import NormalDist


def _probability(p: float) -> None:
    if not math.isfinite(p) or not 0 <= p <= 1:
        raise ValueError('probabilities must be finite and between 0 and 1')


def trials_needed(p: float, half_width: float, z: float = 1.96) -> int:
    """Smallest positive n with Wilson interval radius <= half_width.

    Planning uses the supplied continuous rate p (not rounded successes/n).
    The radius is half the full interval width, not distance from p to a bound.
    """
    _probability(p)
    if not math.isfinite(half_width) or half_width <= 0:
        raise ValueError('half_width must be finite and positive')
    if not math.isfinite(z) or z <= 0:
        raise ValueError('z must be finite and positive')

    def radius(n):
        return z * math.sqrt(n*p*(1-p) + z*z/4) / (n + z*z)

    hi = 1
    while radius(hi) > half_width:
        hi *= 2
    lo = 1
    while lo < hi:
        mid = (lo + hi) // 2
        if radius(mid) <= half_width:
            hi = mid
        else:
            lo = mid + 1
    return lo


def trials_to_distinguish(p1: float, p2: float, alpha: float = .05,
                          power: float = .8) -> int | float:
    """Approximate equal per-arm n for a two-sided two-proportion z-test.

    ceil((z_(1-alpha/2)*sqrt(2*pbar*(1-pbar)) +
          z_power*sqrt(p1*(1-p1)+p2*(1-p2)))**2 / (p1-p2)**2).
    Pooled null variance; unpooled alternative variance; no continuity
    correction. Independent trials/arms are assumed. Equal rates need infinity.
    """
    for p in (p1, p2):
        _probability(p)
    if not math.isfinite(alpha) or not 0 < alpha < 1:
        raise ValueError('alpha must be between 0 and 1')
    if not math.isfinite(power) or not .5 < power < 1:
        raise ValueError('power must be between 0.5 and 1')
    if p1 == p2:
        return math.inf
    normal = NormalDist()
    pooled = (p1 + p2) / 2
    numerator = (normal.inv_cdf(1-alpha/2)*math.sqrt(2*pooled*(1-pooled))
                 + normal.inv_cdf(power)*math.sqrt(p1*(1-p1) + p2*(1-p2)))
    return max(1, math.ceil((numerator / abs(p1-p2))**2))


def fisher_exact_p(a_succ: int, a_n: int, b_succ: int, b_n: int) -> float:
    """Two-sided Fisher p: sum fixed-margin tables no likelier than observed.

    Integer combination weights give an exact tie comparison before the final
    division. Empty arms provide no evidence of a difference (p=1).
    """
    values = (a_succ, a_n, b_succ, b_n)
    if any(isinstance(v, bool) or not isinstance(v, int) for v in values):
        raise ValueError('counts must be integers')
    if not 0 <= a_succ <= a_n or not 0 <= b_succ <= b_n:
        raise ValueError('require 0 <= successes <= trials for both arms')
    successes = a_succ + b_succ
    failures = a_n + b_n - successes
    observed = math.comb(successes, a_succ)*math.comb(failures, a_n-a_succ)
    total = 0
    for x in range(max(0, a_n-failures), min(a_n, successes)+1):
        weight = math.comb(successes, x)*math.comb(failures, a_n-x)
        if weight <= observed:
            total += weight
    return min(1., total / math.comb(a_n+b_n, a_n))


def mcnemar_exact_p(b: int, c: int) -> float:
    """Two-sided exact McNemar p for paired binary outcomes: b = A pass/B fail, c = A fail/B pass."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def _paired(run_a, run_b) -> dict[str, tuple[int, int, int]]:
    """Pair trials by (task_id, seed). Returns task -> (pairs, b, c)."""
    def load(root):
        out = {}
        for line in (Path(root)/'trials.jsonl').read_text().splitlines():
            if line.strip():
                r = json.loads(line)
                if 'seed' in r:
                    out[(r['task_id'], r['seed'])] = bool(r['success'])
        return out
    a, b = load(run_a), load(run_b)
    res: dict[str, list[int]] = {}
    for key in a.keys() & b.keys():
        t = res.setdefault(key[0], [0, 0, 0])
        t[0] += 1
        t[1] += int(a[key] and not b[key])
        t[2] += int(b[key] and not a[key])
    return {k: tuple(v) for k, v in res.items()}


def compare_run_power(run_a: str | Path, run_b: str | Path) -> list[list[str]]:
    """CLI rows for the union of observed tasks; absent arms are not tested."""
    arms = []
    for root in (run_a, run_b):
        counts = {}
        for line in (Path(root)/'trials.jsonl').read_text().splitlines():
            if not line.strip():
                continue
            record = json.loads(line)
            pair = counts.setdefault(record['task_id'], [0, 0])
            pair[0] += int(bool(record['success']))
            pair[1] += 1
        arms.append(counts)
    paired = _paired(run_a, run_b)
    rows = []
    for task in sorted(arms[0].keys() | arms[1].keys()):
        sa, na = arms[0].get(task, (0, 0))
        sb, nb = arms[1].get(task, (0, 0))
        pvalue, needed = 'not measured', 'not measured'
        if na and nb:
            pvalue = f'{fisher_exact_p(sa, na, sb, nb):.6g}'
            needed = str(trials_to_distinguish(sa/na, sb/nb))
        pairs, bb, cc = paired.get(task, (0, 0, 0))
        mc = f'{mcnemar_exact_p(bb, cc):.6g} ({pairs} seed pairs; {bb} A-only, {cc} B-only)' if pairs else 'no shared seeds'
        rows.append([task, f'{sa}/{na}', f'{sb}/{nb}', pvalue, mc, needed])
    return rows
