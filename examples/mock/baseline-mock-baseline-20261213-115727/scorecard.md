# Humanoid benchmark — baseline

Robot: mock-humanoid · Controller: baseline · Suite: baseline · Run: baseline-mock-baseline-20261213-115727 · Date: 2026-12-13T19:57:27+00:00

100/100 reproduced exactly (n=100)

## Overall score

81.0% [mean Wilson bounds 52.5%, 92.3%] (n=10 measured tasks; n=100 trials; n=10 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

70.0% [mean Wilson bounds 41.8%, 87.1%] (n=5 measured tasks; n=50 trials; n=5 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| walk_flat | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 6.16 (5.92–6.46; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| ramp_traverse | n=10 | 80.0% [49.0%, 94.3%] (n=10) | 8.71 (8.15–9.32; n=8) | 0.20 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| curb_step | n=10 | 70.0% [39.7%, 89.2%] (n=10) | 6.36 (5.64–6.68; n=7) | 0.30 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| step_field | n=10 | 40.0% [16.8%, 68.7%] (n=10) | 10.55 (10.44–10.74; n=4) | 0.60 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| stairs | n=10 | 60.0% [31.3%, 83.2%] (n=10) | 10.02 (9.33–10.57; n=6) | 0.40 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## loco_manipulation

80.0% [mean Wilson bounds 49.6%, 93.7%] (n=2 measured tasks; n=20 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| go_through_door | n=10 | 70.0% [39.7%, 89.2%] (n=10) | 10.98 (10.39–11.24; n=7) | 0.30 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| move_tote | n=10 | 90.0% [59.6%, 98.2%] (n=10) | 11.16 (10.06–12.08; n=9) | 0.10 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## manipulation

100.0% [mean Wilson bounds 72.2%, 100.0%] (n=3 measured tasks; n=30 trials; n=3 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| press_buttons | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 4.15 (3.75–4.31; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| turn_valve | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 7.25 (6.67–7.53; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| open_drawer | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 4.91 (4.62–5.21; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 19 (n=100 trials) |


## Failure gallery

19 failed trials have trace SVGs in `videos/`.

## Analysis (LLM-written, not a measurement)

> **Synthetic data.** This run used the mock adapter. It exercises the pipeline and says nothing about any real robot or controller.

**Summary**  
The mock humanoid robot achieved an overall success rate of 81% across 10 tasks, with 100 trials total. Mobility tasks showed the most variability, particularly *step_field* (40%) and *stairs* (60%), both with high fall rates. Manipulation tasks (press_buttons, turn_valve, open_drawer) succeeded in all trials, indicating strong performance in non-locomotion tasks.

**Failure modes**  
Failures occurred primarily during mobility tasks: *ramp_traverse* (2 falls), *curb_step* (3 falls), *step_field* (6 falls), *stairs* (4 falls), and *go_through_door* (3 falls). Falls occurred early (e.g., 0.24–1.24s in *step_field*) or mid-task (e.g., 5.28s in *stairs*), suggesting instability during transitions. *move_tote* had one fall at 2.26s, likely during object interaction.

**Statistical caveats**  
Success rates have wide 95% CIs (e.g., *step_field*: 0.17–0.69), reflecting small sample sizes (n=10 per task). Overlapping intervals prevent confident ranking between tasks (e.g., *ramp_traverse* vs. *stairs*). The adapter is "mock", so results are synthetic and do not reflect real-world robot performance.

**Recommended next tests**  
- Run with a real robot adapter to validate if performance gaps persist.  
- Increase trials for high-failure mobility tasks (e.g., *step_field*, *stairs*) to narrow CIs.  
- Analyze fall timing patterns to identify instability triggers during step transitions.

<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| walk_flat | 42000126 | true | — | 5.88 (n=1) | d078d2364ba2 | [videos/walk_flat_000.svg](videos/walk_flat_000.svg) |
| walk_flat | 42000127 | true | — | 6.26 (n=1) | 0ea588ad315a | [videos/walk_flat_001.svg](videos/walk_flat_001.svg) |
| walk_flat | 42000128 | true | — | 6.12 (n=1) | 461a7082d831 | [videos/walk_flat_002.svg](videos/walk_flat_002.svg) |
| walk_flat | 42000129 | true | — | 6.62 (n=1) | 7c7a2a8a4055 | [videos/walk_flat_003.svg](videos/walk_flat_003.svg) |
| walk_flat | 42000130 | true | — | 6.04 (n=1) | 98126cd96b8d | [videos/walk_flat_004.svg](videos/walk_flat_004.svg) |
| walk_flat | 42000131 | true | — | 5.88 (n=1) | 99bd8e33f953 | [videos/walk_flat_005.svg](videos/walk_flat_005.svg) |
| walk_flat | 42000132 | true | — | 6.52 (n=1) | ff553c718f06 | [videos/walk_flat_006.svg](videos/walk_flat_006.svg) |
| walk_flat | 42000133 | true | — | 6.82 (n=1) | 6a2f2e8121a9 | [videos/walk_flat_007.svg](videos/walk_flat_007.svg) |
| walk_flat | 42000134 | true | — | 6.20 (n=1) | 6ccb9ecac5d0 | [videos/walk_flat_008.svg](videos/walk_flat_008.svg) |
| walk_flat | 42000135 | true | — | 5.88 (n=1) | 5983b9501eaa | [videos/walk_flat_009.svg](videos/walk_flat_009.svg) |
| ramp_traverse | 42010133 | false | fall | 0.58 (n=1) | abbc5e6ef897 | [videos/ramp_traverse_000.svg](videos/ramp_traverse_000.svg) |
| ramp_traverse | 42010134 | true | — | 8.96 (n=1) | 9cba32a8e248 | [videos/ramp_traverse_001.svg](videos/ramp_traverse_001.svg) |
| ramp_traverse | 42010135 | true | — | 8.16 (n=1) | c59ad706c919 | [videos/ramp_traverse_002.svg](videos/ramp_traverse_002.svg) |
| ramp_traverse | 42010136 | true | — | 8.70 (n=1) | 82a7056a9dd8 | [videos/ramp_traverse_003.svg](videos/ramp_traverse_003.svg) |
| ramp_traverse | 42010137 | true | — | 7.98 (n=1) | 412a85bc5243 | [videos/ramp_traverse_004.svg](videos/ramp_traverse_004.svg) |
| ramp_traverse | 42010138 | false | fall | 3.92 (n=1) | a64bfddb3543 | [videos/ramp_traverse_005.svg](videos/ramp_traverse_005.svg) |
| ramp_traverse | 42010139 | true | — | 10.38 (n=1) | 8a43df62d02b | [videos/ramp_traverse_006.svg](videos/ramp_traverse_006.svg) |
| ramp_traverse | 42010140 | true | — | 10.58 (n=1) | 092cf2f6d9c7 | [videos/ramp_traverse_007.svg](videos/ramp_traverse_007.svg) |
| ramp_traverse | 42010141 | true | — | 8.72 (n=1) | 8fa676e05547 | [videos/ramp_traverse_008.svg](videos/ramp_traverse_008.svg) |
| ramp_traverse | 42010142 | true | — | 8.12 (n=1) | 6d1b7f0ae5e5 | [videos/ramp_traverse_009.svg](videos/ramp_traverse_009.svg) |
| curb_step | 42020140 | true | — | 6.74 (n=1) | 23b35a917070 | [videos/curb_step_000.svg](videos/curb_step_000.svg) |
| curb_step | 42020141 | true | — | 5.52 (n=1) | 1a0b13661c1a | [videos/curb_step_001.svg](videos/curb_step_001.svg) |
| curb_step | 42020142 | true | — | 6.62 (n=1) | c845a4b3a659 | [videos/curb_step_002.svg](videos/curb_step_002.svg) |
| curb_step | 42020143 | true | — | 6.36 (n=1) | 04d0fe5f00e6 | [videos/curb_step_003.svg](videos/curb_step_003.svg) |
| curb_step | 42020144 | false | fall | 5.32 (n=1) | 2214d3932c55 | [videos/curb_step_004.svg](videos/curb_step_004.svg) |
| curb_step | 42020145 | true | — | 6.90 (n=1) | 810f9302ffe8 | [videos/curb_step_005.svg](videos/curb_step_005.svg) |
| curb_step | 42020146 | true | — | 5.24 (n=1) | e35392253398 | [videos/curb_step_006.svg](videos/curb_step_006.svg) |
| curb_step | 42020147 | false | fall | 0.24 (n=1) | b17a814ded0b | [videos/curb_step_007.svg](videos/curb_step_007.svg) |
| curb_step | 42020148 | false | fall | 4.78 (n=1) | e54566bf4232 | [videos/curb_step_008.svg](videos/curb_step_008.svg) |
| curb_step | 42020149 | true | — | 5.76 (n=1) | b8b42bc90569 | [videos/curb_step_009.svg](videos/curb_step_009.svg) |
| step_field | 42030147 | true | — | 10.14 (n=1) | 7ade9d836c90 | [videos/step_field_000.svg](videos/step_field_000.svg) |
| step_field | 42030148 | false | fall | 3.90 (n=1) | 0e66bf0f8b4d | [videos/step_field_001.svg](videos/step_field_001.svg) |
| step_field | 42030149 | false | fall | 4.58 (n=1) | 5868ab1b3764 | [videos/step_field_002.svg](videos/step_field_002.svg) |
| step_field | 42030150 | true | — | 11.28 (n=1) | 475d1442cf7b | [videos/step_field_003.svg](videos/step_field_003.svg) |
| step_field | 42030151 | false | fall | 1.24 (n=1) | 1f9d240fc66a | [videos/step_field_004.svg](videos/step_field_004.svg) |
| step_field | 42030152 | false | fall | 9.78 (n=1) | 7f5271e1938b | [videos/step_field_005.svg](videos/step_field_005.svg) |
| step_field | 42030153 | false | fall | 0.72 (n=1) | 9e2a2f8a3b76 | [videos/step_field_006.svg](videos/step_field_006.svg) |
| step_field | 42030154 | true | — | 10.54 (n=1) | 30afd4f20f71 | [videos/step_field_007.svg](videos/step_field_007.svg) |
| step_field | 42030155 | false | fall | 1.04 (n=1) | f1fe73232dd1 | [videos/step_field_008.svg](videos/step_field_008.svg) |
| step_field | 42030156 | true | — | 10.56 (n=1) | 352a7671c9f6 | [videos/step_field_009.svg](videos/step_field_009.svg) |
| stairs | 42040154 | false | fall | 5.28 (n=1) | dbc52a665c36 | [videos/stairs_000.svg](videos/stairs_000.svg) |
| stairs | 42040155 | true | — | 10.08 (n=1) | 6cf640152e27 | [videos/stairs_001.svg](videos/stairs_001.svg) |
| stairs | 42040156 | false | fall | 1.16 (n=1) | 31cf89c5408d | [videos/stairs_002.svg](videos/stairs_002.svg) |
| stairs | 42040157 | true | — | 10.74 (n=1) | 1fff3d0c544f | [videos/stairs_003.svg](videos/stairs_003.svg) |
| stairs | 42040158 | true | — | 9.12 (n=1) | 411743e7c5c2 | [videos/stairs_004.svg](videos/stairs_004.svg) |
| stairs | 42040159 | true | — | 8.72 (n=1) | b518b5b4fe05 | [videos/stairs_005.svg](videos/stairs_005.svg) |
| stairs | 42040160 | false | fall | 1.74 (n=1) | bc65c15e6511 | [videos/stairs_006.svg](videos/stairs_006.svg) |
| stairs | 42040161 | true | — | 11.52 (n=1) | fc3af0c9e283 | [videos/stairs_007.svg](videos/stairs_007.svg) |
| stairs | 42040162 | true | — | 9.96 (n=1) | 9a45ce2205d3 | [videos/stairs_008.svg](videos/stairs_008.svg) |
| stairs | 42040163 | false | fall | 5.22 (n=1) | c5f458c0871b | [videos/stairs_009.svg](videos/stairs_009.svg) |
| go_through_door | 42050161 | true | — | 10.98 (n=1) | fcd62b9791a2 | [videos/go_through_door_000.svg](videos/go_through_door_000.svg) |
| go_through_door | 42050162 | true | — | 9.92 (n=1) | 06cb1ab8e997 | [videos/go_through_door_001.svg](videos/go_through_door_001.svg) |
| go_through_door | 42050163 | true | — | 11.70 (n=1) | 47a246683560 | [videos/go_through_door_002.svg](videos/go_through_door_002.svg) |
| go_through_door | 42050164 | false | fall | 1.98 (n=1) | 8a85609629ec | [videos/go_through_door_003.svg](videos/go_through_door_003.svg) |
| go_through_door | 42050165 | false | fall | 10.32 (n=1) | 332973e85861 | [videos/go_through_door_004.svg](videos/go_through_door_004.svg) |
| go_through_door | 42050166 | true | — | 11.34 (n=1) | f233b4cab0b3 | [videos/go_through_door_005.svg](videos/go_through_door_005.svg) |
| go_through_door | 42050167 | true | — | 11.14 (n=1) | a655be3123c5 | [videos/go_through_door_006.svg](videos/go_through_door_006.svg) |
| go_through_door | 42050168 | false | fall | 7.56 (n=1) | bfcfb0e2da71 | [videos/go_through_door_007.svg](videos/go_through_door_007.svg) |
| go_through_door | 42050169 | true | — | 9.60 (n=1) | 36fcddbee4e7 | [videos/go_through_door_008.svg](videos/go_through_door_008.svg) |
| go_through_door | 42050170 | true | — | 10.86 (n=1) | f8ed45428388 | [videos/go_through_door_009.svg](videos/go_through_door_009.svg) |
| move_tote | 42060168 | true | — | 10.06 (n=1) | 6a427026d171 | [videos/move_tote_000.svg](videos/move_tote_000.svg) |
| move_tote | 42060169 | true | — | 10.20 (n=1) | a56c85f92780 | [videos/move_tote_001.svg](videos/move_tote_001.svg) |
| move_tote | 42060170 | true | — | 12.12 (n=1) | 547bdabff4e3 | [videos/move_tote_002.svg](videos/move_tote_002.svg) |
| move_tote | 42060171 | true | — | 12.08 (n=1) | b3bbd640b951 | [videos/move_tote_003.svg](videos/move_tote_003.svg) |
| move_tote | 42060172 | true | — | 11.30 (n=1) | d4f85a0b1574 | [videos/move_tote_004.svg](videos/move_tote_004.svg) |
| move_tote | 42060173 | true | — | 10.06 (n=1) | e62790b70e84 | [videos/move_tote_005.svg](videos/move_tote_005.svg) |
| move_tote | 42060174 | true | — | 10.04 (n=1) | 9002c083ed23 | [videos/move_tote_006.svg](videos/move_tote_006.svg) |
| move_tote | 42060175 | true | — | 13.18 (n=1) | ffccfd96a59d | [videos/move_tote_007.svg](videos/move_tote_007.svg) |
| move_tote | 42060176 | false | fall | 2.26 (n=1) | 4aa11f2375f2 | [videos/move_tote_008.svg](videos/move_tote_008.svg) |
| move_tote | 42060177 | true | — | 11.16 (n=1) | 28f42993d9f2 | [videos/move_tote_009.svg](videos/move_tote_009.svg) |
| press_buttons | 42070175 | true | — | 4.68 (n=1) | 42a28abb7514 | [videos/press_buttons_000.svg](videos/press_buttons_000.svg) |
| press_buttons | 42070176 | true | — | 3.68 (n=1) | bc97ca2b1cac | [videos/press_buttons_001.svg](videos/press_buttons_001.svg) |
| press_buttons | 42070177 | true | — | 4.14 (n=1) | f2c8da07084a | [videos/press_buttons_002.svg](videos/press_buttons_002.svg) |
| press_buttons | 42070178 | true | — | 3.70 (n=1) | 22263e2f253d | [videos/press_buttons_003.svg](videos/press_buttons_003.svg) |
| press_buttons | 42070179 | true | — | 4.32 (n=1) | 60e7343afaab | [videos/press_buttons_004.svg](videos/press_buttons_004.svg) |
| press_buttons | 42070180 | true | — | 4.28 (n=1) | bc5e01a1ac29 | [videos/press_buttons_005.svg](videos/press_buttons_005.svg) |
| press_buttons | 42070181 | true | — | 3.58 (n=1) | d4b352fad63a | [videos/press_buttons_006.svg](videos/press_buttons_006.svg) |
| press_buttons | 42070182 | true | — | 4.46 (n=1) | 42c522848760 | [videos/press_buttons_007.svg](videos/press_buttons_007.svg) |
| press_buttons | 42070183 | true | — | 4.16 (n=1) | 310adca08987 | [videos/press_buttons_008.svg](videos/press_buttons_008.svg) |
| press_buttons | 42070184 | true | — | 3.92 (n=1) | 7e22e2738fb9 | [videos/press_buttons_009.svg](videos/press_buttons_009.svg) |
| turn_valve | 42080182 | true | — | 10.00 (n=1) | 53618e678108 | [videos/turn_valve_000.svg](videos/turn_valve_000.svg) |
| turn_valve | 42080183 | true | — | 7.44 (n=1) | d6f549cb4d0f | [videos/turn_valve_001.svg](videos/turn_valve_001.svg) |
| turn_valve | 42080184 | true | — | 6.76 (n=1) | 0b814461ebca | [videos/turn_valve_002.svg](videos/turn_valve_002.svg) |
| turn_valve | 42080185 | true | — | 6.52 (n=1) | e9757ab7ec37 | [videos/turn_valve_003.svg](videos/turn_valve_003.svg) |
| turn_valve | 42080186 | true | — | 6.64 (n=1) | ca29def062df | [videos/turn_valve_004.svg](videos/turn_valve_004.svg) |
| turn_valve | 42080187 | true | — | 6.06 (n=1) | aeb89621ebbb | [videos/turn_valve_005.svg](videos/turn_valve_005.svg) |
| turn_valve | 42080188 | true | — | 7.06 (n=1) | 0c2cd553c332 | [videos/turn_valve_006.svg](videos/turn_valve_006.svg) |
| turn_valve | 42080189 | true | — | 7.72 (n=1) | d16a6e77cb0b | [videos/turn_valve_007.svg](videos/turn_valve_007.svg) |
| turn_valve | 42080190 | true | — | 7.54 (n=1) | e4af54e5a70a | [videos/turn_valve_008.svg](videos/turn_valve_008.svg) |
| turn_valve | 42080191 | true | — | 7.48 (n=1) | 09099c4f1f60 | [videos/turn_valve_009.svg](videos/turn_valve_009.svg) |
| open_drawer | 42090189 | true | — | 4.64 (n=1) | 0edd349d1b03 | [videos/open_drawer_000.svg](videos/open_drawer_000.svg) |
| open_drawer | 42090190 | true | — | 5.64 (n=1) | 3e1b56d48c35 | [videos/open_drawer_001.svg](videos/open_drawer_001.svg) |
| open_drawer | 42090191 | true | — | 4.62 (n=1) | 75e8ccb2b586 | [videos/open_drawer_002.svg](videos/open_drawer_002.svg) |
| open_drawer | 42090192 | true | — | 4.74 (n=1) | ec7bf06ef43b | [videos/open_drawer_003.svg](videos/open_drawer_003.svg) |
| open_drawer | 42090193 | true | — | 5.70 (n=1) | e5459b06089b | [videos/open_drawer_004.svg](videos/open_drawer_004.svg) |
| open_drawer | 42090194 | true | — | 5.08 (n=1) | 80ad77bab5ce | [videos/open_drawer_005.svg](videos/open_drawer_005.svg) |
| open_drawer | 42090195 | true | — | 4.42 (n=1) | 64e6c305acf1 | [videos/open_drawer_006.svg](videos/open_drawer_006.svg) |
| open_drawer | 42090196 | true | — | 5.24 (n=1) | 271e70b274a2 | [videos/open_drawer_007.svg](videos/open_drawer_007.svg) |
| open_drawer | 42090197 | true | — | 4.36 (n=1) | 2243955f88a9 | [videos/open_drawer_008.svg](videos/open_drawer_008.svg) |
| open_drawer | 42090198 | true | — | 5.10 (n=1) | f1096144f28c | [videos/open_drawer_009.svg](videos/open_drawer_009.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/baseline.yaml --controller baseline --out examples/mock -q --no-report
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "baseline-mock-baseline-20261213-115727",
  "suite": {
    "name": "baseline",
    "path": "suites/baseline.yaml",
    "sha256": "d7cf41798d9de127010be0f1e9665e36ebc73049948c8762ef5b6378091474cb",
    "n_tasks": 10,
    "trials_per_task": 10
  },
  "adapter": {
    "name": "mock",
    "sim": "hbench-mock",
    "sim_version": "1",
    "fixed_dt": 0.02,
    "controller": "baseline",
    "controller_checksum": "mock-baseline-v1",
    "robot": "mock-humanoid",
    "deterministic": true,
    "adapter_kwargs": {
      "controller": "baseline",
      "dt": 0.02,
      "drift": false,
      "crash_task": null
    }
  },
  "robot": "mock-humanoid",
  "controller": "baseline",
  "controller_checksum": "mock-baseline-v1",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": null
  },
  "seeds": {
    "base_seed": 42,
    "trials_per_task": 10,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "walk_flat": [
        42000126,
        42000127,
        42000128,
        42000129,
        42000130,
        42000131,
        42000132,
        42000133,
        42000134,
        42000135
      ],
      "ramp_traverse": [
        42010133,
        42010134,
        42010135,
        42010136,
        42010137,
        42010138,
        42010139,
        42010140,
        42010141,
        42010142
      ],
      "curb_step": [
        42020140,
        42020141,
        42020142,
        42020143,
        42020144,
        42020145,
        42020146,
        42020147,
        42020148,
        42020149
      ],
      "step_field": [
        42030147,
        42030148,
        42030149,
        42030150,
        42030151,
        42030152,
        42030153,
        42030154,
        42030155,
        42030156
      ],
      "stairs": [
        42040154,
        42040155,
        42040156,
        42040157,
        42040158,
        42040159,
        42040160,
        42040161,
        42040162,
        42040163
      ],
      "go_through_door": [
        42050161,
        42050162,
        42050163,
        42050164,
        42050165,
        42050166,
        42050167,
        42050168,
        42050169,
        42050170
      ],
      "move_tote": [
        42060168,
        42060169,
        42060170,
        42060171,
        42060172,
        42060173,
        42060174,
        42060175,
        42060176,
        42060177
      ],
      "press_buttons": [
        42070175,
        42070176,
        42070177,
        42070178,
        42070179,
        42070180,
        42070181,
        42070182,
        42070183,
        42070184
      ],
      "turn_valve": [
        42080182,
        42080183,
        42080184,
        42080185,
        42080186,
        42080187,
        42080188,
        42080189,
        42080190,
        42080191
      ],
      "open_drawer": [
        42090189,
        42090190,
        42090191,
        42090192,
        42090193,
        42090194,
        42090195,
        42090196,
        42090197,
        42090198
      ]
    }
  },
  "git": {
    "commit": "2553da74fc0ff91f9c08e09ba17ba516f39113ea",
    "dirty": true
  },
  "platform": {
    "os": "Darwin 27.0.0",
    "machine": "arm64",
    "cpu": "Apple M2",
    "gpu": "Apple arm64 integrated",
    "python": "3.12.13"
  },
  "packages": {
    "hbench": "0.1.0",
    "pyyaml": "6.0.4"
  },
  "started_at": "2026-12-13T19:57:27+00:00",
  "ended_at": "2026-12-13T19:57:27+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/baseline.yaml",
    "--controller",
    "baseline",
    "--out",
    "examples/mock",
    "-q",
    "--no-report"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift."
}
```
</details>
