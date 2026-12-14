# Run comparison: g1_can_give-kinema-scripted_g1_can_handover_give-20261213-175619 vs g1_can_give_no_level-kinema-scripted_g1_can_handover_give_no_level-20261213-180011

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: g1_can_give-kinema-scripted_g1_can_handover_give-20261213-175619 [95% CI] | B: g1_can_give_no_level-kinema-scripted_g1_can_handover_give_no_level-20261213-180011 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| can_give_g1 (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -100.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=1.78e-15 (50 pairs: 50 A-only, 0 B-only) | p=1.98e-29 | 7.68 (n=50) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
