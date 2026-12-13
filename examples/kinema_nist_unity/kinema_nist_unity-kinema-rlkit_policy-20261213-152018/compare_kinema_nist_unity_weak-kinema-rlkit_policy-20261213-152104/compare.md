# Run comparison: kinema_nist_unity-kinema-rlkit_policy-20261213-152018 vs kinema_nist_unity_weak-kinema-rlkit_policy-20261213-152104

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: kinema_nist_unity-kinema-rlkit_policy-20261213-152018 [95% CI] | B: kinema_nist_unity_weak-kinema-rlkit_policy-20261213-152104 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| drawer (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -100.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=1.78e-15 (50 pairs: 50 A-only, 0 B-only) | p=1.98e-29 | 0.50 (n=50) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
| lever_latch (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 92.0% [81.2%, 96.8%] (n=50) | -8.0 pp (n=50 A; n=50 B) | overlapping intervals | p=0.125 (50 pairs: 4 A-only, 0 B-only) | p=0.117 | 0.29 (n=50) | 0.30 (n=46) | 0.00 (n=50) | 0.00 (n=50) |
