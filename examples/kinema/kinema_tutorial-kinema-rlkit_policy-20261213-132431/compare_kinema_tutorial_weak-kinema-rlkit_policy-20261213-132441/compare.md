# Run comparison: kinema_tutorial-kinema-rlkit_policy-20261213-132431 vs kinema_tutorial_weak-kinema-rlkit_policy-20261213-132441

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: kinema_tutorial-kinema-rlkit_policy-20261213-132431 [95% CI] | B: kinema_tutorial_weak-kinema-rlkit_policy-20261213-132441 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| tutorial_reach | 100.0% [92.9%, 100.0%] (n=50) | 12.0% [5.6%, 23.8%] (n=50) | -88.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=1.14e-13 (50 pairs: 44 A-only, 0 B-only) | p=6.44e-22 | 0.32 (n=50) | 0.40 (n=6) | 0.00 (n=50) | 0.00 (n=50) |
