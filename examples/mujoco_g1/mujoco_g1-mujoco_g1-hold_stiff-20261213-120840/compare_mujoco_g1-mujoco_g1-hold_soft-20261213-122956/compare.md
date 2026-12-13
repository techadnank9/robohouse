# Run comparison: mujoco_g1-mujoco_g1-hold_stiff-20261213-120840 vs mujoco_g1-mujoco_g1-hold_soft-20261213-122956

Task rates show Wilson 95% confidence intervals. Differences are percentage points (B − A). Non-overlap is a descriptive flag. When both runs used the same seeds, trials are paired and the exact McNemar test (counts of seeds where only one controller passed) is the appropriate test; Fisher exact ignores pairing. p-values are not adjusted for multiple tasks. Compare task definitions, robot, controller, and environment before attributing changes.

| Task | A: mujoco_g1-mujoco_g1-hold_stiff-20261213-120840 [95% CI] | B: mujoco_g1-mujoco_g1-hold_soft-20261213-122956 [95% CI] | Difference B − A | Interval check | Paired by seed: exact McNemar | Unpaired: Fisher exact | A median time, s | B median time, s | A falls/trial | B falls/trial |
|---|---|---|---|---|---|---|---|---|---|---|
| stand_still (provisional) | 100.0% [83.9%, 100.0%] (n=20) | 100.0% [83.9%, 100.0%] (n=20) | +0.0 pp (n=20 A; n=20 B) | overlapping intervals | p=1 (20 pairs: 0 A-only, 0 B-only) | p=1 | 6.00 (n=20) | 6.00 (n=20) | 0.00 (n=20) | 0.00 (n=20) |
| push_recovery_lateral (provisional) | 60.0% [38.7%, 78.1%] (n=20) | 45.0% [25.8%, 65.8%] (n=20) | -15.0 pp (n=20 A; n=20 B) | overlapping intervals | p=0.25 (20 pairs: 3 A-only, 0 B-only) | p=0.527 | 6.00 (n=12) | 6.00 (n=9) | 0.40 (n=20) | 0.55 (n=20) |
| push_recovery_sagittal (provisional) | 50.0% [29.9%, 70.1%] (n=20) | 45.0% [25.8%, 65.8%] (n=20) | -5.0 pp (n=20 A; n=20 B) | overlapping intervals | p=1 (20 pairs: 1 A-only, 0 B-only) | p=1 | 6.00 (n=10) | 6.00 (n=9) | 0.50 (n=20) | 0.55 (n=20) |
| slope_stand (provisional) | 75.0% [53.1%, 88.8%] (n=20) | 40.0% [21.9%, 61.3%] (n=20) | -35.0 pp (n=20 A; n=20 B) | overlapping intervals | p=0.0156 (20 pairs: 7 A-only, 0 B-only) | p=0.0536 | 6.00 (n=15) | 6.00 (n=8) | 0.25 (n=20) | 0.60 (n=20) |
