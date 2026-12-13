# Run comparison: g1_walk-g1_walk-rl_walk_0.5-20261213-125640 vs g1_walk-g1_walk-rl_walk_0.8-20261213-125702

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: g1_walk-g1_walk-rl_walk_0.5-20261213-125640 [95% CI] | B: g1_walk-g1_walk-rl_walk_0.8-20261213-125702 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| walk_flat (provisional) | 100.0% [91.2%, 100.0%] (n=40) | 100.0% [91.2%, 100.0%] (n=40) | +0.0 pp (n=40 A; n=40 B) | overlapping intervals | p=1 (40 pairs: 0 A-only, 0 B-only) | p=1 | 6.64 (n=40) | 4.40 (n=40) | 0.00 (n=40) | 0.00 (n=40) |
| curb_step (provisional) | 47.5% [32.9%, 62.5%] (n=40) | 70.0% [54.6%, 81.9%] (n=40) | +22.5 pp (n=40 A; n=40 B) | overlapping intervals | p=0.00391 (40 pairs: 0 A-only, 9 B-only) | p=0.0685 | 6.92 (n=19) | 4.56 (n=28) | 0.53 (n=40) | 0.30 (n=40) |
| ramp_traverse (provisional) | 87.5% [73.9%, 94.5%] (n=40) | 100.0% [91.2%, 100.0%] (n=40) | +12.5 pp (n=40 A; n=40 B) | overlapping intervals | p=0.0625 (40 pairs: 0 A-only, 5 B-only) | p=0.0547 | 10.02 (n=35) | 5.96 (n=40) | 0.00 (n=40) | 0.00 (n=40) |
| step_field (provisional) | 82.5% [68.0%, 91.3%] (n=40) | 72.5% [57.2%, 83.9%] (n=40) | -10.0 pp (n=40 A; n=40 B) | overlapping intervals | p=0.388 (40 pairs: 8 A-only, 4 B-only) | p=0.422 | 7.02 (n=33) | 4.70 (n=29) | 0.17 (n=40) | 0.25 (n=40) |
| walk_push (provisional) | 77.5% [62.5%, 87.7%] (n=40) | 90.0% [76.9%, 96.0%] (n=40) | +12.5 pp (n=40 A; n=40 B) | overlapping intervals | p=0.0625 (40 pairs: 0 A-only, 5 B-only) | p=0.225 | 6.88 (n=31) | 4.49 (n=36) | 0.03 (n=40) | 0.03 (n=40) |
