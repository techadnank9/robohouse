# Run comparison: kinema_nist_unity-kinema-rlkit_policy-20261213-142349 vs kinema_nist_unity_weak-kinema-rlkit_policy-20261213-142418

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: kinema_nist_unity-kinema-rlkit_policy-20261213-142349 [95% CI] | B: kinema_nist_unity_weak-kinema-rlkit_policy-20261213-142418 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| drawer (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 18.0% [9.8%, 30.8%] (n=50) | -82.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=9.09e-13 (50 pairs: 41 A-only, 0 B-only) | p=2.49e-19 | 0.52 (n=50) | 1.16 (n=9) | 0.00 (n=50) | 0.00 (n=50) |
| lever_latch (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 90.0% [78.6%, 95.7%] (n=50) | -10.0 pp (n=50 A; n=50 B) | overlapping intervals | p=0.0625 (50 pairs: 5 A-only, 0 B-only) | p=0.0563 | 0.30 (n=50) | 0.38 (n=45) | 0.00 (n=50) | 0.00 (n=50) |
