# Run comparison: g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158 vs g1_can_handover_firm_squeeze-kinema-scripted_g1_can_handover_firm_squeeze-20261213-163213

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158 [95% CI] | B: g1_can_handover_firm_squeeze-kinema-scripted_g1_can_handover_firm_squeeze-20261213-163213 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| can_handover_g1 (provisional) | 92.0% [81.2%, 96.8%] (n=50) | 84.0% [71.5%, 91.7%] (n=50) | -8.0 pp (n=50 A; n=50 B) | overlapping intervals | p=0.388 (50 pairs: 8 A-only, 4 B-only) | p=0.357 | 2.90 (n=46) | 2.62 (n=42) | 0.00 (n=50) | 0.00 (n=50) |
