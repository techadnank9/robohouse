# Run comparison: kinema_nist_g1-kinema-rlkit_policy-20261213-152703 vs kinema_nist_g1_weak-kinema-rlkit_policy-20261213-152808

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: kinema_nist_g1-kinema-rlkit_policy-20261213-152703 [95% CI] | B: kinema_nist_g1_weak-kinema-rlkit_policy-20261213-152808 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| drawer_g1 (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 76.0% [62.6%, 85.7%] (n=50) | -24.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=0.000488 (50 pairs: 12 A-only, 0 B-only) | p=0.000231 | 0.44 (n=50) | 1.23 (n=38) | 0.00 (n=50) | 0.00 (n=50) |
| lever_latch_g1 (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -100.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=1.78e-15 (50 pairs: 50 A-only, 0 B-only) | p=1.98e-29 | 0.42 (n=50) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
