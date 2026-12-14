# Run comparison: g1_dex3_can_handover-kinema-scripted_g1_dex3_handover_full-20261213-182136 vs g1_dex3_can_handover_no_finger_close-kinema-scripted_g1_dex3_handover_no_finger_close-20261213-182225

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: g1_dex3_can_handover-kinema-scripted_g1_dex3_handover_full-20261213-182136 [95% CI] | B: g1_dex3_can_handover_no_finger_close-kinema-scripted_g1_dex3_handover_no_finger_close-20261213-182225 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| can_hand_g1_dex3 (provisional) | 100.0% [92.9%, 100.0%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -100.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=1.78e-15 (50 pairs: 50 A-only, 0 B-only) | p=1.98e-29 | 13.22 (n=50) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
