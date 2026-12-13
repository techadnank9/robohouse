# Humanoid benchmark — baseline

Robot: mock-humanoid · Controller: cautious · Suite: baseline · Run: baseline-mock-cautious-20261213-115727 · Date: 2026-12-13T19:57:27+00:00

100/100 reproduced exactly (n=100)

## Overall score

92.0% [mean Wilson bounds 63.3%, 97.4%] (n=10 measured tasks; n=100 trials; n=10 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

88.0% [mean Wilson bounds 59.0%, 95.9%] (n=5 measured tasks; n=50 trials; n=5 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| walk_flat | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 8.81 (8.47–9.22; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| ramp_traverse | n=10 | 90.0% [59.6%, 98.2%] (n=10) | 12.44 (11.66–14.18; n=9) | 0.10 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| curb_step | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 9.03 (8.24–9.48; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| step_field | n=10 | 60.0% [31.3%, 83.2%] (n=10) | 15.10 (15.07–15.84; n=6) | 0.40 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| stairs | n=10 | 90.0% [59.6%, 98.2%] (n=10) | 14.40 (12.92–15.34; n=9) | 0.10 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## loco_manipulation

90.0% [mean Wilson bounds 60.6%, 97.2%] (n=2 measured tasks; n=20 trials; n=2 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| go_through_door | n=10 | 80.0% [49.0%, 94.3%] (n=10) | 15.65 (15.15–15.99; n=8) | 0.20 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| move_tote | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 16.03 (14.43–17.29; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## manipulation

100.0% [mean Wilson bounds 72.2%, 100.0%] (n=3 measured tasks; n=30 trials; n=3 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| press_buttons | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 5.93 (5.34–6.14; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| turn_valve | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 10.15 (9.51–10.68; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| open_drawer | n=10 | 100.0% [72.2%, 100.0%] (n=10) | 6.99 (6.61–7.44; n=10) | 0.00 (n=10) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 8 (n=100 trials) |


## Failure gallery

8 failed trials have trace SVGs in `videos/`.

<details><summary>Per-trial observations (n=100)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| walk_flat | 42000126 | true | — | 8.42 (n=1) | 85f4555fc13b | [videos/walk_flat_000.svg](videos/walk_flat_000.svg) |
| walk_flat | 42000127 | true | — | 8.92 (n=1) | 51ab41cf3f25 | [videos/walk_flat_001.svg](videos/walk_flat_001.svg) |
| walk_flat | 42000128 | true | — | 8.74 (n=1) | c7bd7d0d191c | [videos/walk_flat_002.svg](videos/walk_flat_002.svg) |
| walk_flat | 42000129 | true | — | 9.48 (n=1) | 7a63ef7d4c8e | [videos/walk_flat_003.svg](videos/walk_flat_003.svg) |
| walk_flat | 42000130 | true | — | 8.64 (n=1) | 75d216bb46e8 | [videos/walk_flat_004.svg](videos/walk_flat_004.svg) |
| walk_flat | 42000131 | true | — | 8.40 (n=1) | bf96b0a234fe | [videos/walk_flat_005.svg](videos/walk_flat_005.svg) |
| walk_flat | 42000132 | true | — | 9.32 (n=1) | 3f6a1ad75be1 | [videos/walk_flat_006.svg](videos/walk_flat_006.svg) |
| walk_flat | 42000133 | true | — | 9.66 (n=1) | 7f533b50d3de | [videos/walk_flat_007.svg](videos/walk_flat_007.svg) |
| walk_flat | 42000134 | true | — | 8.88 (n=1) | 5359b0a2e3fe | [videos/walk_flat_008.svg](videos/walk_flat_008.svg) |
| walk_flat | 42000135 | true | — | 8.38 (n=1) | 8cf7fe30c913 | [videos/walk_flat_009.svg](videos/walk_flat_009.svg) |
| ramp_traverse | 42010133 | false | fall | 12.50 (n=1) | 846294e491b2 | [videos/ramp_traverse_000.svg](videos/ramp_traverse_000.svg) |
| ramp_traverse | 42010134 | true | — | 12.78 (n=1) | b8fdc155ec17 | [videos/ramp_traverse_001.svg](videos/ramp_traverse_001.svg) |
| ramp_traverse | 42010135 | true | — | 11.66 (n=1) | f094a84de458 | [videos/ramp_traverse_002.svg](videos/ramp_traverse_002.svg) |
| ramp_traverse | 42010136 | true | — | 12.44 (n=1) | a3dc0cc73faf | [videos/ramp_traverse_003.svg](videos/ramp_traverse_003.svg) |
| ramp_traverse | 42010137 | true | — | 11.38 (n=1) | dba06b974993 | [videos/ramp_traverse_004.svg](videos/ramp_traverse_004.svg) |
| ramp_traverse | 42010138 | true | — | 14.18 (n=1) | 6059934a7138 | [videos/ramp_traverse_005.svg](videos/ramp_traverse_005.svg) |
| ramp_traverse | 42010139 | true | — | 14.86 (n=1) | 211f6c15529e | [videos/ramp_traverse_006.svg](videos/ramp_traverse_006.svg) |
| ramp_traverse | 42010140 | true | — | 15.14 (n=1) | b50777a204c0 | [videos/ramp_traverse_007.svg](videos/ramp_traverse_007.svg) |
| ramp_traverse | 42010141 | true | — | 12.44 (n=1) | 79ae269f2a03 | [videos/ramp_traverse_008.svg](videos/ramp_traverse_008.svg) |
| ramp_traverse | 42010142 | true | — | 11.60 (n=1) | 1b037e613278 | [videos/ramp_traverse_009.svg](videos/ramp_traverse_009.svg) |
| curb_step | 42020140 | true | — | 9.60 (n=1) | 50b50151548c | [videos/curb_step_000.svg](videos/curb_step_000.svg) |
| curb_step | 42020141 | true | — | 7.88 (n=1) | ec1fd09cd266 | [videos/curb_step_001.svg](videos/curb_step_001.svg) |
| curb_step | 42020142 | true | — | 9.44 (n=1) | a46d11bb6381 | [videos/curb_step_002.svg](videos/curb_step_002.svg) |
| curb_step | 42020143 | true | — | 9.10 (n=1) | f6a0ff49418f | [videos/curb_step_003.svg](videos/curb_step_003.svg) |
| curb_step | 42020144 | true | — | 8.30 (n=1) | e72f2028cca7 | [videos/curb_step_004.svg](videos/curb_step_004.svg) |
| curb_step | 42020145 | true | — | 9.86 (n=1) | 3f2f065390c7 | [videos/curb_step_005.svg](videos/curb_step_005.svg) |
| curb_step | 42020146 | true | — | 7.46 (n=1) | ad81924f5822 | [videos/curb_step_006.svg](videos/curb_step_006.svg) |
| curb_step | 42020147 | true | — | 9.50 (n=1) | 6427e1659b98 | [videos/curb_step_007.svg](videos/curb_step_007.svg) |
| curb_step | 42020148 | true | — | 8.96 (n=1) | eb108b2f5bea | [videos/curb_step_008.svg](videos/curb_step_008.svg) |
| curb_step | 42020149 | true | — | 8.22 (n=1) | 43bc2371bfd9 | [videos/curb_step_009.svg](videos/curb_step_009.svg) |
| step_field | 42030147 | true | — | 14.48 (n=1) | c23c272ae20a | [videos/step_field_000.svg](videos/step_field_000.svg) |
| step_field | 42030148 | true | — | 16.08 (n=1) | a5cf02296954 | [videos/step_field_001.svg](videos/step_field_001.svg) |
| step_field | 42030149 | false | fall | 4.58 (n=1) | be444406f8a2 | [videos/step_field_002.svg](videos/step_field_002.svg) |
| step_field | 42030150 | false | fall | 12.60 (n=1) | 5410563855dd | [videos/step_field_003.svg](videos/step_field_003.svg) |
| step_field | 42030151 | false | fall | 3.30 (n=1) | 60e025b18894 | [videos/step_field_004.svg](videos/step_field_004.svg) |
| step_field | 42030152 | false | fall | 9.78 (n=1) | a9f18e54b9c1 | [videos/step_field_005.svg](videos/step_field_005.svg) |
| step_field | 42030153 | true | — | 17.64 (n=1) | 7f60687ccef7 | [videos/step_field_006.svg](videos/step_field_006.svg) |
| step_field | 42030154 | true | — | 15.08 (n=1) | 1709e1eb37d1 | [videos/step_field_007.svg](videos/step_field_007.svg) |
| step_field | 42030155 | true | — | 15.12 (n=1) | 8f370becd157 | [videos/step_field_008.svg](videos/step_field_008.svg) |
| step_field | 42030156 | true | — | 15.06 (n=1) | 5aa2409a9c10 | [videos/step_field_009.svg](videos/step_field_009.svg) |
| stairs | 42040154 | true | — | 15.34 (n=1) | ceaaad7c0ccb | [videos/stairs_000.svg](videos/stairs_000.svg) |
| stairs | 42040155 | true | — | 14.40 (n=1) | e8185e72439e | [videos/stairs_001.svg](videos/stairs_001.svg) |
| stairs | 42040156 | true | — | 14.58 (n=1) | 8e5a876544d1 | [videos/stairs_002.svg](videos/stairs_002.svg) |
| stairs | 42040157 | true | — | 15.36 (n=1) | 561a0d1824ab | [videos/stairs_003.svg](videos/stairs_003.svg) |
| stairs | 42040158 | true | — | 13.02 (n=1) | f2dd4220d19b | [videos/stairs_004.svg](videos/stairs_004.svg) |
| stairs | 42040159 | true | — | 12.40 (n=1) | d076dbd0a0bb | [videos/stairs_005.svg](videos/stairs_005.svg) |
| stairs | 42040160 | true | — | 12.88 (n=1) | 60876506036d | [videos/stairs_006.svg](videos/stairs_006.svg) |
| stairs | 42040161 | true | — | 16.44 (n=1) | ac4e53cc0224 | [videos/stairs_007.svg](videos/stairs_007.svg) |
| stairs | 42040162 | false | fall | 11.86 (n=1) | 60adec749617 | [videos/stairs_008.svg](videos/stairs_008.svg) |
| stairs | 42040163 | true | — | 12.92 (n=1) | 4f836f161530 | [videos/stairs_009.svg](videos/stairs_009.svg) |
| go_through_door | 42050161 | true | — | 15.72 (n=1) | 69b801f16dfe | [videos/go_through_door_000.svg](videos/go_through_door_000.svg) |
| go_through_door | 42050162 | true | — | 14.16 (n=1) | 82cb72f1093d | [videos/go_through_door_001.svg](videos/go_through_door_001.svg) |
| go_through_door | 42050163 | true | — | 16.72 (n=1) | 7641964220a0 | [videos/go_through_door_002.svg](videos/go_through_door_002.svg) |
| go_through_door | 42050164 | false | fall | 1.98 (n=1) | 5fb997ecfeeb | [videos/go_through_door_003.svg](videos/go_through_door_003.svg) |
| go_through_door | 42050165 | true | — | 15.58 (n=1) | ba27b7ee8842 | [videos/go_through_door_004.svg](videos/go_through_door_004.svg) |
| go_through_door | 42050166 | true | — | 16.22 (n=1) | 2ad082bfcde9 | [videos/go_through_door_005.svg](videos/go_through_door_005.svg) |
| go_through_door | 42050167 | true | — | 15.92 (n=1) | 69631c2c87bb | [videos/go_through_door_006.svg](videos/go_through_door_006.svg) |
| go_through_door | 42050168 | false | fall | 7.56 (n=1) | 2faff522530b | [videos/go_through_door_007.svg](videos/go_through_door_007.svg) |
| go_through_door | 42050169 | true | — | 13.70 (n=1) | c00c3b052e47 | [videos/go_through_door_008.svg](videos/go_through_door_008.svg) |
| go_through_door | 42050170 | true | — | 15.48 (n=1) | 34adb35bea7b | [videos/go_through_door_009.svg](videos/go_through_door_009.svg) |
| move_tote | 42060168 | true | — | 14.38 (n=1) | c08cee809044 | [videos/move_tote_000.svg](videos/move_tote_000.svg) |
| move_tote | 42060169 | true | — | 14.58 (n=1) | 634514caa38e | [videos/move_tote_001.svg](videos/move_tote_001.svg) |
| move_tote | 42060170 | true | — | 17.30 (n=1) | a00982a8cf5a | [videos/move_tote_002.svg](videos/move_tote_002.svg) |
| move_tote | 42060171 | true | — | 17.24 (n=1) | e57ef96f12bc | [videos/move_tote_003.svg](videos/move_tote_003.svg) |
| move_tote | 42060172 | true | — | 16.14 (n=1) | e3e17688a5c6 | [videos/move_tote_004.svg](videos/move_tote_004.svg) |
| move_tote | 42060173 | true | — | 14.38 (n=1) | a7898462d750 | [videos/move_tote_005.svg](videos/move_tote_005.svg) |
| move_tote | 42060174 | true | — | 14.34 (n=1) | ba2fe5cc58bc | [videos/move_tote_006.svg](videos/move_tote_006.svg) |
| move_tote | 42060175 | true | — | 18.82 (n=1) | cbeed3e30e0a | [videos/move_tote_007.svg](videos/move_tote_007.svg) |
| move_tote | 42060176 | true | — | 17.52 (n=1) | 00ada79fe16e | [videos/move_tote_008.svg](videos/move_tote_008.svg) |
| move_tote | 42060177 | true | — | 15.92 (n=1) | c254a56e1802 | [videos/move_tote_009.svg](videos/move_tote_009.svg) |
| press_buttons | 42070175 | true | — | 6.68 (n=1) | b153a191a14b | [videos/press_buttons_000.svg](videos/press_buttons_000.svg) |
| press_buttons | 42070176 | true | — | 5.26 (n=1) | a0cb1f14495a | [videos/press_buttons_001.svg](videos/press_buttons_001.svg) |
| press_buttons | 42070177 | true | — | 5.92 (n=1) | 7e9d424ba5a3 | [videos/press_buttons_002.svg](videos/press_buttons_002.svg) |
| press_buttons | 42070178 | true | — | 5.24 (n=1) | 56c031c20b9e | [videos/press_buttons_003.svg](videos/press_buttons_003.svg) |
| press_buttons | 42070179 | true | — | 6.16 (n=1) | aac7a0cecefe | [videos/press_buttons_004.svg](videos/press_buttons_004.svg) |
| press_buttons | 42070180 | true | — | 6.10 (n=1) | a175720715b5 | [videos/press_buttons_005.svg](videos/press_buttons_005.svg) |
| press_buttons | 42070181 | true | — | 5.12 (n=1) | adba4dbff434 | [videos/press_buttons_006.svg](videos/press_buttons_006.svg) |
| press_buttons | 42070182 | true | — | 6.38 (n=1) | 7787a52da232 | [videos/press_buttons_007.svg](videos/press_buttons_007.svg) |
| press_buttons | 42070183 | true | — | 5.94 (n=1) | f2be6402302b | [videos/press_buttons_008.svg](videos/press_buttons_008.svg) |
| press_buttons | 42070184 | true | — | 5.58 (n=1) | 7ada6efd2d92 | [videos/press_buttons_009.svg](videos/press_buttons_009.svg) |
| turn_valve | 42080182 | true | — | 10.22 (n=1) | 865c23f16c74 | [videos/turn_valve_000.svg](videos/turn_valve_000.svg) |
| turn_valve | 42080183 | true | — | 10.62 (n=1) | 815fdcfa6402 | [videos/turn_valve_001.svg](videos/turn_valve_001.svg) |
| turn_valve | 42080184 | true | — | 9.64 (n=1) | a759e312f858 | [videos/turn_valve_002.svg](videos/turn_valve_002.svg) |
| turn_valve | 42080185 | true | — | 9.32 (n=1) | 88089407dc7e | [videos/turn_valve_003.svg](videos/turn_valve_003.svg) |
| turn_valve | 42080186 | true | — | 9.46 (n=1) | 2aa4b359f0ba | [videos/turn_valve_004.svg](videos/turn_valve_004.svg) |
| turn_valve | 42080187 | true | — | 8.66 (n=1) | ec429e0fd50a | [videos/turn_valve_005.svg](videos/turn_valve_005.svg) |
| turn_valve | 42080188 | true | — | 10.08 (n=1) | 0ce9dae9d4ed | [videos/turn_valve_006.svg](videos/turn_valve_006.svg) |
| turn_valve | 42080189 | true | — | 11.02 (n=1) | 823d11acbac6 | [videos/turn_valve_007.svg](videos/turn_valve_007.svg) |
| turn_valve | 42080190 | true | — | 10.76 (n=1) | e54cdb5b5630 | [videos/turn_valve_008.svg](videos/turn_valve_008.svg) |
| turn_valve | 42080191 | true | — | 10.70 (n=1) | 6807779fe7b0 | [videos/turn_valve_009.svg](videos/turn_valve_009.svg) |
| open_drawer | 42090189 | true | — | 6.64 (n=1) | 6620b2ad3689 | [videos/open_drawer_000.svg](videos/open_drawer_000.svg) |
| open_drawer | 42090190 | true | — | 8.04 (n=1) | ed9400c83592 | [videos/open_drawer_001.svg](videos/open_drawer_001.svg) |
| open_drawer | 42090191 | true | — | 6.60 (n=1) | 05864c515960 | [videos/open_drawer_002.svg](videos/open_drawer_002.svg) |
| open_drawer | 42090192 | true | — | 6.76 (n=1) | c21fbd81810a | [videos/open_drawer_003.svg](videos/open_drawer_003.svg) |
| open_drawer | 42090193 | true | — | 8.12 (n=1) | 94688afa14a2 | [videos/open_drawer_004.svg](videos/open_drawer_004.svg) |
| open_drawer | 42090194 | true | — | 7.22 (n=1) | aa58bcef4713 | [videos/open_drawer_005.svg](videos/open_drawer_005.svg) |
| open_drawer | 42090195 | true | — | 6.32 (n=1) | 56d890d6363b | [videos/open_drawer_006.svg](videos/open_drawer_006.svg) |
| open_drawer | 42090196 | true | — | 7.48 (n=1) | aefe07e707fe | [videos/open_drawer_007.svg](videos/open_drawer_007.svg) |
| open_drawer | 42090197 | true | — | 6.24 (n=1) | a80609882c4a | [videos/open_drawer_008.svg](videos/open_drawer_008.svg) |
| open_drawer | 42090198 | true | — | 7.30 (n=1) | d2602ea3a2cd | [videos/open_drawer_009.svg](videos/open_drawer_009.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/baseline.yaml --controller cautious --out examples/mock -q --no-report
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "baseline-mock-cautious-20261213-115727",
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
    "controller": "cautious",
    "controller_checksum": "mock-cautious-v1",
    "robot": "mock-humanoid",
    "deterministic": true,
    "adapter_kwargs": {
      "controller": "cautious",
      "dt": 0.02,
      "drift": false,
      "crash_task": null
    }
  },
  "robot": "mock-humanoid",
  "controller": "cautious",
  "controller_checksum": "mock-cautious-v1",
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
    "cautious",
    "--out",
    "examples/mock",
    "-q",
    "--no-report"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift."
}
```
</details>
