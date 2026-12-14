# Run comparison: g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158 vs g1_can_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-163229

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158 [95% CI] | B: g1_can_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-163229 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| can_handover_g1 (provisional) | 92.0% [81.2%, 96.8%] (n=50) | 0.0% [0.0%, 7.1%] (n=50) | -92.0 pp (n=50 A; n=50 B) | non-overlapping intervals | p=2.84e-14 (50 pairs: 46 A-only, 0 B-only) | p=6.27e-24 | 2.90 (n=46) | — (n=0) | 0.00 (n=50) | 0.00 (n=50) |
