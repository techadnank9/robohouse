# Statistics and what a benchmark can claim

## Success rates: Wilson intervals

Each task is a binomial success count out of n trials. We show the rate and a
Wilson score 95% confidence interval, with z=1.96. Unlike the simple Wald
interval, Wilson behaves sensibly near zero or perfect success and at small n,
and stays within [0, 1]. Ten successes in ten trials do not establish certainty
of success. An unmeasured task has n=0 and an uninformative [0, 1] interval;
it is not counted as a failed task.

The overall score is an unweighted mean of measured task rates, not a pooled
success count. Thus a task with many trials cannot outweigh another task.
Missing tasks and different suite versions can make rows incomparable even
when suite names match. Inspect the run scorecards and manifests. Means of task
Wilson bounds, when shown in reports, are descriptive bounds, not a confidence
interval for the overall score.

The leaderboard retains one row per run rather than merging repeated runs.
Its `rank-stable?` column compares only the leader and runner-up. If any
corresponding task intervals overlap, it says no; if no intervals overlap, it
says yes. Different measured task sets give unknown. This is a descriptive
screen, not a statistical test, a simultaneous confidence statement, or proof
of ordering. Other rows are not assessed. Ties are ordered by run path.

## Timing: medians on successes

Completion time is summarized only for successful trials. Failed attempts may
stop early or time out, so their durations are not completion times. The median
resists a few unusually slow completions; the interquartile range describes
the middle half of successful times. Always read this alongside success rate:
a controller that rarely succeeds can have a deceptively fast successful-trial
median. With no successful trials, completion time is not measured.

The report also computes a percentile bootstrap 95% interval for the median:
resample successful times with replacement, recompute the median, and take the
2.5th and 97.5th percentiles. The default is 2,000 resamples with a fixed RNG
seed. This measures sampling uncertainty conditional on success. Very small
samples, particularly a single observation, can give degenerate intervals;
more resampling cannot replace more trials. Independence and representative
sampling remain assumptions.

## Comparing controllers: Fisher's exact test

For each task, construct a 2-by-2 table of successes and failures for A and B.
The two-sided Fisher exact p-value conditions on the margins and sums the
probabilities of all feasible tables no more likely than the observed table.
The implementation uses `math.comb` and exact integer weight comparisons before
converting the final ratio to a float. For 8/10 versus 2/10, p=0.0230141.
A p-value is not the probability that the controllers are equal and does not
measure practical importance. Report the rates, sample sizes, and intervals.

The CLI reports unadjusted per-task p-values. Testing many tasks increases the
chance of a false positive; confirmatory work needs a prespecified primary
outcome or a multiple-comparison procedure. Fisher here assumes independent
arms. If controllers are tested on matched seeds/scenes, outcomes may be
paired; analyze discordant pairs with an appropriate paired test instead of
interpreting the independent-arm calculation as conclusive.

## Planning enough trials

`trials_needed(p, half_width, z=1.96)` searches for the smallest positive n
whose Wilson radius is at most the requested half-width. It evaluates the
continuous anticipated rate p rather than rounding p*n to an integer count.
The half-width is half the full interval width, not the greatest distance
from the observed rate to an endpoint. This is a planning calculation; the
realized rate and interval may differ.

| Anticipated rate | n for ±10 percentage points | n for ±5 percentage points |
|---|---:|---:|
| 0.5 | 93 | 381 |
| 0.7 | 78 | 320 |
| 0.9 | 37 | 141 |

For two independent equal-sized arms, the approximate per-arm sample size is

```text
pbar = (p1 + p2) / 2
n = ceil((z_(1-alpha/2) sqrt(2 pbar (1-pbar))
          + z_power sqrt(p1 (1-p1) + p2 (1-p2)))² / (p1-p2)²)
```

This uses pooled variance under the null and unpooled variance under the
alternative, without continuity correction. Defaults are two-sided alpha=0.05
and power=0.80. It is a normal-approximation planning formula, not exact power
for Fisher's test; it is less reliable for very sparse expected counts or
boundary rates. Equal anticipated rates return infinity. Supported target
power is strictly between 0.5 and 1.

| Anticipated rates | n per arm | Total trials |
|---|---:|---:|
| 0.6 vs 0.8 | 82 | 164 |
| 0.7 vs 0.8 | 294 | 588 |

```sh
hbench power --p 0.6 --half-width 0.1
hbench power --p1 0.71 --p2 0.58
hbench power --runs results/run-a results/run-b
hbench leaderboard examples results --out leaderboard/
```

The runs mode uses observed rates as exploratory planning inputs. This is not
an estimate of achieved power and can be unstable at small n. A task absent
from either arm is reported as not measured. Prefer a practically meaningful
prespecified difference when planning a confirmatory experiment.

## Determinism is different from statistical certainty

Seeded reruns can reproduce the same trials, state hashes, and report numbers.
Unity physics determinism is limited to the same build on the same machine.
The verify badge records what was actually rerun, including its sample size;
it does not validate all possible scenes or seeds.

Replaying the same seeds does not create new independent observations. Even
perfectly reproducible results from ten trials still have the uncertainty of
ten trials. More independent, representative seeds narrow statistical
uncertainty; fixed builds, recorded manifests, and deterministic reruns make
those measurements auditable. Neither guarantees performance outside the
tested task and seed distribution.
