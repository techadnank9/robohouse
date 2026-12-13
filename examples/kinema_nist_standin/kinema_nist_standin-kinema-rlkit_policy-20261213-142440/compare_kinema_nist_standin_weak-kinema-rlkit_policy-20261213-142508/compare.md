# Run comparison: kinema_nist_standin-kinema-rlkit_policy-20261213-142440 vs kinema_nist_standin_weak-kinema-rlkit_policy-20261213-142508

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: kinema_nist_standin-kinema-rlkit_policy-20261213-142440 [95% CI] | B: kinema_nist_standin_weak-kinema-rlkit_policy-20261213-142508 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| drawer (provisional) | 82.0% [69.2%, 90.2%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -82.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=9.09e-13 (50 pairs: 41 A-only, 0 B-only) | p=2.49e-19 | 1.58 (n=41) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
| lever_latch (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 100.0% [92.9%, 100.0%] (n=50) | +0.0 pp (n=50 A; n=50 B) | overlapping intervals | p=1 (50 pairs: 0 A-only, 0 B-only) | p=1 | 0.30 (n=50) | 0.32 (n=50) | 0.00 (n=50) | 0.00 (n=50) |
| cabinet (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 4.0% [1.1%, 13.5%] (n=50) | -96.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=7.11e-15 (50 pairs: 48 A-only, 0 B-only) | p=2.63e-26 | 0.40 (n=50) | 1.46 (n=2) | 0.00 (n=50) | 0.00 (n=50) |
| door (provisional) | 98.0% [89.5%, 99.6%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -98.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=3.55e-15 (50 pairs: 49 A-only, 0 B-only) | p=1.01e-27 | 0.40 (n=49) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
