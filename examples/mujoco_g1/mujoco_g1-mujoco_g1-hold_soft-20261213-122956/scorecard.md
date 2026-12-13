# Humanoid benchmark — mujoco_g1

Robot: unitree_g1 (mujoco_menagerie) · Controller: hold_soft · Suite: mujoco_g1 · Run: mujoco_g1-mujoco_g1-hold_soft-20261213-122956 · Date: 2026-12-13T20:29:56+00:00

80/80 reproduced exactly (n=80)

## Overall score

57.5% [mean Wilson bounds 39.4%, 73.2%] (n=4 measured tasks; n=80 trials; n=4 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

57.5% [mean Wilson bounds 39.4%, 73.2%] (n=4 measured tasks; n=80 trials; n=4 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| stand_still | n=20 | 100.0% [83.9%, 100.0%] (n=20) | 6.00 (6.00–6.00; n=20) | 0.00 (n=20) | hbench control task (not in NIST list) | provisional |
| push_recovery_lateral | n=20 | 45.0% [25.8%, 65.8%] (n=20) | 6.00 (6.00–6.00; n=9) | 0.55 (n=20) | hbench (disturbance rejection; not in NIST list) | provisional |
| push_recovery_sagittal | n=20 | 45.0% [25.8%, 65.8%] (n=20) | 6.00 (6.00–6.00; n=9) | 0.55 (n=20) | hbench (disturbance rejection; not in NIST list) | provisional |
| slope_stand | n=20 | 40.0% [21.9%, 61.3%] (n=20) | 6.00 (6.00–6.00; n=8) | 0.60 (n=20) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 34 (n=80 trials) |


## Failure gallery

34 failed trials have trace SVGs in `videos/`.

<details><summary>Per-trial observations (n=80)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| stand_still | 0 | true | — | 6.00 (n=1) | 6769004e64c7 | [videos/stand_still_000.svg](videos/stand_still_000.svg) |
| stand_still | 1 | true | — | 6.00 (n=1) | d55cac522d3c | [videos/stand_still_001.svg](videos/stand_still_001.svg) |
| stand_still | 2 | true | — | 6.00 (n=1) | 4f345aaf3ad2 | [videos/stand_still_002.svg](videos/stand_still_002.svg) |
| stand_still | 3 | true | — | 6.00 (n=1) | 72b290c396a7 | [videos/stand_still_003.svg](videos/stand_still_003.svg) |
| stand_still | 4 | true | — | 6.00 (n=1) | cdb56f634754 | [videos/stand_still_004.svg](videos/stand_still_004.svg) |
| stand_still | 5 | true | — | 6.00 (n=1) | 0e748bb5d039 | [videos/stand_still_005.svg](videos/stand_still_005.svg) |
| stand_still | 6 | true | — | 6.00 (n=1) | 3c5bb9faea81 | [videos/stand_still_006.svg](videos/stand_still_006.svg) |
| stand_still | 7 | true | — | 6.00 (n=1) | 4d324e98b222 | [videos/stand_still_007.svg](videos/stand_still_007.svg) |
| stand_still | 8 | true | — | 6.00 (n=1) | 5fe739a4cb0a | [videos/stand_still_008.svg](videos/stand_still_008.svg) |
| stand_still | 9 | true | — | 6.00 (n=1) | 3032f9c94bff | [videos/stand_still_009.svg](videos/stand_still_009.svg) |
| stand_still | 10 | true | — | 6.00 (n=1) | 151643077224 | [videos/stand_still_010.svg](videos/stand_still_010.svg) |
| stand_still | 11 | true | — | 6.00 (n=1) | c2ab0eade03a | [videos/stand_still_011.svg](videos/stand_still_011.svg) |
| stand_still | 12 | true | — | 6.00 (n=1) | 7e34084635b1 | [videos/stand_still_012.svg](videos/stand_still_012.svg) |
| stand_still | 13 | true | — | 6.00 (n=1) | 101c0dd30190 | [videos/stand_still_013.svg](videos/stand_still_013.svg) |
| stand_still | 14 | true | — | 6.00 (n=1) | f1356235bd8f | [videos/stand_still_014.svg](videos/stand_still_014.svg) |
| stand_still | 15 | true | — | 6.00 (n=1) | 842bd714e949 | [videos/stand_still_015.svg](videos/stand_still_015.svg) |
| stand_still | 16 | true | — | 6.00 (n=1) | 18b57aaa6113 | [videos/stand_still_016.svg](videos/stand_still_016.svg) |
| stand_still | 17 | true | — | 6.00 (n=1) | 8d4e1b3cd3a2 | [videos/stand_still_017.svg](videos/stand_still_017.svg) |
| stand_still | 18 | true | — | 6.00 (n=1) | ff385ab02240 | [videos/stand_still_018.svg](videos/stand_still_018.svg) |
| stand_still | 19 | true | — | 6.00 (n=1) | 7ee5751765ae | [videos/stand_still_019.svg](videos/stand_still_019.svg) |
| push_recovery_lateral | 10007 | false | fall | 3.36 (n=1) | b96fa4fcca13 | [videos/push_recovery_lateral_000.svg](videos/push_recovery_lateral_000.svg) |
| push_recovery_lateral | 10008 | true | — | 6.00 (n=1) | 3275d139e822 | [videos/push_recovery_lateral_001.svg](videos/push_recovery_lateral_001.svg) |
| push_recovery_lateral | 10009 | false | fall | 3.56 (n=1) | 60c2c0bd4e74 | [videos/push_recovery_lateral_002.svg](videos/push_recovery_lateral_002.svg) |
| push_recovery_lateral | 10010 | true | — | 6.00 (n=1) | 12818a241c0f | [videos/push_recovery_lateral_003.svg](videos/push_recovery_lateral_003.svg) |
| push_recovery_lateral | 10011 | false | fall | 3.32 (n=1) | 10b6101c1496 | [videos/push_recovery_lateral_004.svg](videos/push_recovery_lateral_004.svg) |
| push_recovery_lateral | 10012 | false | fall | 3.18 (n=1) | d345ffc620cd | [videos/push_recovery_lateral_005.svg](videos/push_recovery_lateral_005.svg) |
| push_recovery_lateral | 10013 | true | — | 6.00 (n=1) | 22b366e4878c | [videos/push_recovery_lateral_006.svg](videos/push_recovery_lateral_006.svg) |
| push_recovery_lateral | 10014 | false | fall | 3.62 (n=1) | c17d9e36ba63 | [videos/push_recovery_lateral_007.svg](videos/push_recovery_lateral_007.svg) |
| push_recovery_lateral | 10015 | false | fall | 3.30 (n=1) | f1cc9b999714 | [videos/push_recovery_lateral_008.svg](videos/push_recovery_lateral_008.svg) |
| push_recovery_lateral | 10016 | false | fall | 3.34 (n=1) | bf4843bff597 | [videos/push_recovery_lateral_009.svg](videos/push_recovery_lateral_009.svg) |
| push_recovery_lateral | 10017 | true | — | 6.00 (n=1) | 76964c4bfcce | [videos/push_recovery_lateral_010.svg](videos/push_recovery_lateral_010.svg) |
| push_recovery_lateral | 10018 | false | fall | 3.02 (n=1) | 199e5fc7b94c | [videos/push_recovery_lateral_011.svg](videos/push_recovery_lateral_011.svg) |
| push_recovery_lateral | 10019 | true | — | 6.00 (n=1) | a60d267d3e88 | [videos/push_recovery_lateral_012.svg](videos/push_recovery_lateral_012.svg) |
| push_recovery_lateral | 10020 | false | fall | 3.26 (n=1) | 59149353dc5a | [videos/push_recovery_lateral_013.svg](videos/push_recovery_lateral_013.svg) |
| push_recovery_lateral | 10021 | false | fall | 2.72 (n=1) | 224d9c6fc143 | [videos/push_recovery_lateral_014.svg](videos/push_recovery_lateral_014.svg) |
| push_recovery_lateral | 10022 | true | — | 6.00 (n=1) | e5976c8ef0c3 | [videos/push_recovery_lateral_015.svg](videos/push_recovery_lateral_015.svg) |
| push_recovery_lateral | 10023 | false | fall | 3.14 (n=1) | 932a89912e2c | [videos/push_recovery_lateral_016.svg](videos/push_recovery_lateral_016.svg) |
| push_recovery_lateral | 10024 | true | — | 6.00 (n=1) | c6acfe485912 | [videos/push_recovery_lateral_017.svg](videos/push_recovery_lateral_017.svg) |
| push_recovery_lateral | 10025 | true | — | 6.00 (n=1) | 51b6bb9144a4 | [videos/push_recovery_lateral_018.svg](videos/push_recovery_lateral_018.svg) |
| push_recovery_lateral | 10026 | true | — | 6.00 (n=1) | ddc8b1315132 | [videos/push_recovery_lateral_019.svg](videos/push_recovery_lateral_019.svg) |
| push_recovery_sagittal | 20014 | true | — | 6.00 (n=1) | a6a2c9252207 | [videos/push_recovery_sagittal_000.svg](videos/push_recovery_sagittal_000.svg) |
| push_recovery_sagittal | 20015 | true | — | 6.00 (n=1) | e44c22167c1d | [videos/push_recovery_sagittal_001.svg](videos/push_recovery_sagittal_001.svg) |
| push_recovery_sagittal | 20016 | false | fall | 2.92 (n=1) | 2a8728989f42 | [videos/push_recovery_sagittal_002.svg](videos/push_recovery_sagittal_002.svg) |
| push_recovery_sagittal | 20017 | false | fall | 3.18 (n=1) | 0bd584649eac | [videos/push_recovery_sagittal_003.svg](videos/push_recovery_sagittal_003.svg) |
| push_recovery_sagittal | 20018 | false | fall | 3.98 (n=1) | 7f8f5b6a9101 | [videos/push_recovery_sagittal_004.svg](videos/push_recovery_sagittal_004.svg) |
| push_recovery_sagittal | 20019 | false | fall | 2.98 (n=1) | 874ef49c091d | [videos/push_recovery_sagittal_005.svg](videos/push_recovery_sagittal_005.svg) |
| push_recovery_sagittal | 20020 | false | fall | 3.38 (n=1) | 4fb46cb381be | [videos/push_recovery_sagittal_006.svg](videos/push_recovery_sagittal_006.svg) |
| push_recovery_sagittal | 20021 | true | — | 6.00 (n=1) | 9f0f1a1608e7 | [videos/push_recovery_sagittal_007.svg](videos/push_recovery_sagittal_007.svg) |
| push_recovery_sagittal | 20022 | true | — | 6.00 (n=1) | 4d7198c1d74c | [videos/push_recovery_sagittal_008.svg](videos/push_recovery_sagittal_008.svg) |
| push_recovery_sagittal | 20023 | false | fall | 3.18 (n=1) | f203891e794b | [videos/push_recovery_sagittal_009.svg](videos/push_recovery_sagittal_009.svg) |
| push_recovery_sagittal | 20024 | true | — | 6.00 (n=1) | 169d9c903c29 | [videos/push_recovery_sagittal_010.svg](videos/push_recovery_sagittal_010.svg) |
| push_recovery_sagittal | 20025 | false | fall | 2.98 (n=1) | 3905acbae5f4 | [videos/push_recovery_sagittal_011.svg](videos/push_recovery_sagittal_011.svg) |
| push_recovery_sagittal | 20026 | true | — | 6.00 (n=1) | 6ea590b7710c | [videos/push_recovery_sagittal_012.svg](videos/push_recovery_sagittal_012.svg) |
| push_recovery_sagittal | 20027 | false | fall | 3.34 (n=1) | cb94779cb89d | [videos/push_recovery_sagittal_013.svg](videos/push_recovery_sagittal_013.svg) |
| push_recovery_sagittal | 20028 | false | fall | 3.68 (n=1) | e6b23185a9c1 | [videos/push_recovery_sagittal_014.svg](videos/push_recovery_sagittal_014.svg) |
| push_recovery_sagittal | 20029 | true | — | 6.00 (n=1) | 768fc76b4a41 | [videos/push_recovery_sagittal_015.svg](videos/push_recovery_sagittal_015.svg) |
| push_recovery_sagittal | 20030 | true | — | 6.00 (n=1) | 2148de7e867c | [videos/push_recovery_sagittal_016.svg](videos/push_recovery_sagittal_016.svg) |
| push_recovery_sagittal | 20031 | false | fall | 3.06 (n=1) | c35d1a956fa7 | [videos/push_recovery_sagittal_017.svg](videos/push_recovery_sagittal_017.svg) |
| push_recovery_sagittal | 20032 | false | fall | 4.02 (n=1) | f5de23d2d798 | [videos/push_recovery_sagittal_018.svg](videos/push_recovery_sagittal_018.svg) |
| push_recovery_sagittal | 20033 | true | — | 6.00 (n=1) | 1e6107e95f04 | [videos/push_recovery_sagittal_019.svg](videos/push_recovery_sagittal_019.svg) |
| slope_stand | 30021 | false | fall | 1.46 (n=1) | 6a339dac54ce | [videos/slope_stand_000.svg](videos/slope_stand_000.svg) |
| slope_stand | 30022 | true | — | 6.00 (n=1) | 8707c9b75f9c | [videos/slope_stand_001.svg](videos/slope_stand_001.svg) |
| slope_stand | 30023 | false | fall | 1.56 (n=1) | d2aec9cdc8fa | [videos/slope_stand_002.svg](videos/slope_stand_002.svg) |
| slope_stand | 30024 | false | fall | 1.38 (n=1) | f4aece439b1d | [videos/slope_stand_003.svg](videos/slope_stand_003.svg) |
| slope_stand | 30025 | true | — | 6.00 (n=1) | 003f8e7e752a | [videos/slope_stand_004.svg](videos/slope_stand_004.svg) |
| slope_stand | 30026 | false | fall | 1.34 (n=1) | 0d6413b3af0b | [videos/slope_stand_005.svg](videos/slope_stand_005.svg) |
| slope_stand | 30027 | false | fall | 1.32 (n=1) | ae82dba69f18 | [videos/slope_stand_006.svg](videos/slope_stand_006.svg) |
| slope_stand | 30028 | true | — | 6.00 (n=1) | 9ab35eada87d | [videos/slope_stand_007.svg](videos/slope_stand_007.svg) |
| slope_stand | 30029 | true | — | 6.00 (n=1) | b9406e444aa4 | [videos/slope_stand_008.svg](videos/slope_stand_008.svg) |
| slope_stand | 30030 | false | fall | 1.40 (n=1) | 9a28fcc18f61 | [videos/slope_stand_009.svg](videos/slope_stand_009.svg) |
| slope_stand | 30031 | false | fall | 3.06 (n=1) | 0994d2cd5992 | [videos/slope_stand_010.svg](videos/slope_stand_010.svg) |
| slope_stand | 30032 | true | — | 6.00 (n=1) | 1b33ad797e8d | [videos/slope_stand_011.svg](videos/slope_stand_011.svg) |
| slope_stand | 30033 | false | fall | 2.10 (n=1) | f5b9b77d52ca | [videos/slope_stand_012.svg](videos/slope_stand_012.svg) |
| slope_stand | 30034 | false | fall | 1.24 (n=1) | d2431f584890 | [videos/slope_stand_013.svg](videos/slope_stand_013.svg) |
| slope_stand | 30035 | true | — | 6.00 (n=1) | 4ffd1b2409bb | [videos/slope_stand_014.svg](videos/slope_stand_014.svg) |
| slope_stand | 30036 | false | fall | 1.72 (n=1) | a87c4947357d | [videos/slope_stand_015.svg](videos/slope_stand_015.svg) |
| slope_stand | 30037 | true | — | 6.00 (n=1) | 5bc2e0048ad7 | [videos/slope_stand_016.svg](videos/slope_stand_016.svg) |
| slope_stand | 30038 | false | fall | 2.26 (n=1) | 610b2b4c16a7 | [videos/slope_stand_017.svg](videos/slope_stand_017.svg) |
| slope_stand | 30039 | false | fall | 1.52 (n=1) | b09b51cbcafa | [videos/slope_stand_018.svg](videos/slope_stand_018.svg) |
| slope_stand | 30040 | true | — | 6.00 (n=1) | a6c6ba83a7ad | [videos/slope_stand_019.svg](videos/slope_stand_019.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/mujoco_g1.yaml --adapter mujoco_g1 --controller hold_soft --out examples/mujoco_g1 -q --no-report
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "mujoco_g1-mujoco_g1-hold_soft-20261213-122956",
  "suite": {
    "name": "mujoco_g1",
    "path": "suites/mujoco_g1.yaml",
    "sha256": "825cc7b4b710926a2e39c169b96c413a954362373cc9d0bed233c5c5d2d77b9e",
    "n_tasks": 4,
    "trials_per_task": 20
  },
  "adapter": {
    "name": "mujoco_g1",
    "sim": "mujoco",
    "sim_version": "4.1.0",
    "robot": "unitree_g1 (mujoco_menagerie)",
    "model_sha256": "1b026daf4f34b7fffd9c57ac4f4f79afbb05fd2b77f21406fedb72f59c9f8f3c",
    "fixed_dt": 0.02,
    "physics_dt": 0.002,
    "solver_iterations": 100,
    "integrator": 3,
    "enhanced_determinism": "MuJoCo is deterministic for the same binary on the same machine",
    "controller": "hold_soft",
    "controller_checksum": "posture-hold kp_scale=0.4",
    "adapter_kwargs": {
      "controller": "hold_soft",
      "model_path": null,
      "capture_video": false,
      "video_dir": null,
      "fps": 25,
      "width": 480,
      "height": 270
    }
  },
  "robot": "unitree_g1 (mujoco_menagerie)",
  "controller": "hold_soft",
  "controller_checksum": "posture-hold kp_scale=0.4",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": 100,
    "enhanced_determinism": "MuJoCo is deterministic for the same binary on the same machine"
  },
  "seeds": {
    "base_seed": 0,
    "trials_per_task": 20,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "stand_still": [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8,
        9,
        10,
        11,
        12,
        13,
        14,
        15,
        16,
        17,
        18,
        19
      ],
      "push_recovery_lateral": [
        10007,
        10008,
        10009,
        10010,
        10011,
        10012,
        10013,
        10014,
        10015,
        10016,
        10017,
        10018,
        10019,
        10020,
        10021,
        10022,
        10023,
        10024,
        10025,
        10026
      ],
      "push_recovery_sagittal": [
        20014,
        20015,
        20016,
        20017,
        20018,
        20019,
        20020,
        20021,
        20022,
        20023,
        20024,
        20025,
        20026,
        20027,
        20028,
        20029,
        20030,
        20031,
        20032,
        20033
      ],
      "slope_stand": [
        30021,
        30022,
        30023,
        30024,
        30025,
        30026,
        30027,
        30028,
        30029,
        30030,
        30031,
        30032,
        30033,
        30034,
        30035,
        30036,
        30037,
        30038,
        30039,
        30040
      ]
    }
  },
  "git": {
    "commit": "24979712ef7962149c04223ada061387256928ab",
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
    "pyyaml": "6.0.4",
    "numpy": "2.5.5"
  },
  "started_at": "2026-12-13T20:29:56+00:00",
  "ended_at": "2026-12-13T20:30:01+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/mujoco_g1.yaml",
    "--adapter",
    "mujoco_g1",
    "--controller",
    "hold_soft",
    "--out",
    "examples/mujoco_g1",
    "-q",
    "--no-report"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift."
}
```
</details>
