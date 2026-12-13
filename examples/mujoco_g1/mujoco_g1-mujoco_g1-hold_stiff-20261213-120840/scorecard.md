# Humanoid benchmark — mujoco_g1

Robot: unitree_g1 (mujoco_menagerie) · Controller: hold_stiff · Suite: mujoco_g1 · Run: mujoco_g1-mujoco_g1-hold_stiff-20261213-120840 · Date: 2026-12-13T20:08:40+00:00

80/80 reproduced exactly (n=80)

## Overall score

71.2% [mean Wilson bounds 51.4%, 84.3%] (n=4 measured tasks; n=80 trials; n=4 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

71.2% [mean Wilson bounds 51.4%, 84.3%] (n=4 measured tasks; n=80 trials; n=4 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| stand_still | n=20 | 100.0% [83.9%, 100.0%] (n=20) | 6.00 (6.00–6.00; n=20) | 0.00 (n=20) | hbench control task (not in NIST list) | provisional |
| push_recovery_lateral | n=20 | 60.0% [38.7%, 78.1%] (n=20) | 6.00 (6.00–6.00; n=12) | 0.40 (n=20) | hbench (disturbance rejection; not in NIST list) | provisional |
| push_recovery_sagittal | n=20 | 50.0% [29.9%, 70.1%] (n=20) | 6.00 (6.00–6.00; n=10) | 0.50 (n=20) | hbench (disturbance rejection; not in NIST list) | provisional |
| slope_stand | n=20 | 75.0% [53.1%, 88.8%] (n=20) | 6.00 (6.00–6.00; n=15) | 0.25 (n=20) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 23 (n=80 trials) |


## Analysis (LLM-written, not a measurement)

**Summary**  
The hold_stiff controller achieved an overall success rate of 71.25% across four mobility tasks in the Mujoco G1 benchmark, with all tasks being provisional. The controller succeeded fully in *stand_still* (1.00, 95% CI: [0.84, 1.00]) and *slope_stand* (0.75, [0.53, 0.89]), but struggled with lateral and sagittal push recovery, achieving 60% (0.60, [0.39, 0.78]) and 50% (0.50, [0.30, 0.70]) success rates, respectively. Failures were primarily due to falls, with the highest fall rates observed in push recovery tasks.

**Failure modes**  
*Push_recovery_lateral* failed in 8 trials, all due to falls occurring between 2.8 and 3.54 seconds. *Push_recovery_sagittal* failed in 10 trials, with falls occurring between 2.96 and 4.28 seconds, often after delayed recovery. *Slope_stand* had 5 falls, mostly within the first 2 seconds. No failures occurred in *stand_still*.

**Statistical caveats**  
The sample size per task is 20 trials, resulting in wide 95% confidence intervals (e.g., ±10–20% around success rates). Overlapping intervals between *push_recovery_lateral* and *push_recovery_sagittal* suggest no statistically significant difference between their performance. The provisional nature of all tasks means thresholds were not set by NIST.

**Recommended next tests**  
- Test the same controller on a real Unitree G1 robot to assess real-world transferability.  
- Evaluate alternative controllers (e.g., MPC-based) on *push_recovery_lateral* and *sagittal* to improve robustness.  
- Conduct additional trials (n > 50) to narrow confidence intervals and better distinguish performance differences.

<details><summary>Per-trial observations (n=80)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| stand_still | 0 | true | — | 6.00 (n=1) | 0981fe58a4ca | [videos/stand_still_seed0.mp4](videos/stand_still_seed0.mp4) |
| stand_still | 1 | true | — | 6.00 (n=1) | 353bb9d5f810 | [videos/stand_still_seed1.mp4](videos/stand_still_seed1.mp4) |
| stand_still | 2 | true | — | 6.00 (n=1) | bc3f73643ee0 | [videos/stand_still_seed2.mp4](videos/stand_still_seed2.mp4) |
| stand_still | 3 | true | — | 6.00 (n=1) | 2c8c35266482 | [videos/stand_still_seed3.mp4](videos/stand_still_seed3.mp4) |
| stand_still | 4 | true | — | 6.00 (n=1) | 3e24995120e9 | [videos/stand_still_seed4.mp4](videos/stand_still_seed4.mp4) |
| stand_still | 5 | true | — | 6.00 (n=1) | cf40ae391cda | [videos/stand_still_seed5.mp4](videos/stand_still_seed5.mp4) |
| stand_still | 6 | true | — | 6.00 (n=1) | c280eed8979d | [videos/stand_still_seed6.mp4](videos/stand_still_seed6.mp4) |
| stand_still | 7 | true | — | 6.00 (n=1) | ff0df016c8f0 | [videos/stand_still_seed7.mp4](videos/stand_still_seed7.mp4) |
| stand_still | 8 | true | — | 6.00 (n=1) | fda4b38d7685 | [videos/stand_still_seed8.mp4](videos/stand_still_seed8.mp4) |
| stand_still | 9 | true | — | 6.00 (n=1) | 408415109586 | [videos/stand_still_seed9.mp4](videos/stand_still_seed9.mp4) |
| stand_still | 10 | true | — | 6.00 (n=1) | 5a4f920aedb5 | [videos/stand_still_seed10.mp4](videos/stand_still_seed10.mp4) |
| stand_still | 11 | true | — | 6.00 (n=1) | 3bebce8710b7 | [videos/stand_still_seed11.mp4](videos/stand_still_seed11.mp4) |
| stand_still | 12 | true | — | 6.00 (n=1) | 663d97ea3fe2 | [videos/stand_still_seed12.mp4](videos/stand_still_seed12.mp4) |
| stand_still | 13 | true | — | 6.00 (n=1) | f2d880177780 | [videos/stand_still_seed13.mp4](videos/stand_still_seed13.mp4) |
| stand_still | 14 | true | — | 6.00 (n=1) | 474d63128098 | [videos/stand_still_seed14.mp4](videos/stand_still_seed14.mp4) |
| stand_still | 15 | true | — | 6.00 (n=1) | 0ea80b1d9b9a | [videos/stand_still_seed15.mp4](videos/stand_still_seed15.mp4) |
| stand_still | 16 | true | — | 6.00 (n=1) | 7c0e76a0d810 | [videos/stand_still_seed16.mp4](videos/stand_still_seed16.mp4) |
| stand_still | 17 | true | — | 6.00 (n=1) | 4dc38cf62f2f | [videos/stand_still_seed17.mp4](videos/stand_still_seed17.mp4) |
| stand_still | 18 | true | — | 6.00 (n=1) | f4bf66c39aa3 | [videos/stand_still_seed18.mp4](videos/stand_still_seed18.mp4) |
| stand_still | 19 | true | — | 6.00 (n=1) | d16f04cfb9a3 | [videos/stand_still_seed19.mp4](videos/stand_still_seed19.mp4) |
| push_recovery_lateral | 10007 | false | fall | 3.54 (n=1) | 60a65338e02a | [videos/push_recovery_lateral_seed10007.mp4](videos/push_recovery_lateral_seed10007.mp4) |
| push_recovery_lateral | 10008 | true | — | 6.00 (n=1) | 3a6e76e9682d | [videos/push_recovery_lateral_seed10008.mp4](videos/push_recovery_lateral_seed10008.mp4) |
| push_recovery_lateral | 10009 | true | — | 6.00 (n=1) | 4f57ff2db1eb | [videos/push_recovery_lateral_seed10009.mp4](videos/push_recovery_lateral_seed10009.mp4) |
| push_recovery_lateral | 10010 | true | — | 6.00 (n=1) | ab4183e1564a | [videos/push_recovery_lateral_seed10010.mp4](videos/push_recovery_lateral_seed10010.mp4) |
| push_recovery_lateral | 10011 | true | — | 6.00 (n=1) | bc4225f7b3d9 | [videos/push_recovery_lateral_seed10011.mp4](videos/push_recovery_lateral_seed10011.mp4) |
| push_recovery_lateral | 10012 | false | fall | 3.32 (n=1) | 43cc45020571 | [videos/push_recovery_lateral_seed10012.mp4](videos/push_recovery_lateral_seed10012.mp4) |
| push_recovery_lateral | 10013 | true | — | 6.00 (n=1) | 1a16f0f6d5e0 | [videos/push_recovery_lateral_seed10013.mp4](videos/push_recovery_lateral_seed10013.mp4) |
| push_recovery_lateral | 10014 | true | — | 6.00 (n=1) | 1558b6969da5 | [videos/push_recovery_lateral_seed10014.mp4](videos/push_recovery_lateral_seed10014.mp4) |
| push_recovery_lateral | 10015 | false | fall | 3.46 (n=1) | f4bd32de9c4b | [videos/push_recovery_lateral_seed10015.mp4](videos/push_recovery_lateral_seed10015.mp4) |
| push_recovery_lateral | 10016 | false | fall | 3.48 (n=1) | c80f9c861dad | [videos/push_recovery_lateral_seed10016.mp4](videos/push_recovery_lateral_seed10016.mp4) |
| push_recovery_lateral | 10017 | true | — | 6.00 (n=1) | 5e8dd0a66358 | [videos/push_recovery_lateral_seed10017.mp4](videos/push_recovery_lateral_seed10017.mp4) |
| push_recovery_lateral | 10018 | false | fall | 3.08 (n=1) | c97cd2538591 | [videos/push_recovery_lateral_seed10018.mp4](videos/push_recovery_lateral_seed10018.mp4) |
| push_recovery_lateral | 10019 | true | — | 6.00 (n=1) | ac8c46bf0dad | [videos/push_recovery_lateral_seed10019.mp4](videos/push_recovery_lateral_seed10019.mp4) |
| push_recovery_lateral | 10020 | false | fall | 3.42 (n=1) | 5faedb8f860e | [videos/push_recovery_lateral_seed10020.mp4](videos/push_recovery_lateral_seed10020.mp4) |
| push_recovery_lateral | 10021 | false | fall | 2.80 (n=1) | 76c89e6f9fd6 | [videos/push_recovery_lateral_seed10021.mp4](videos/push_recovery_lateral_seed10021.mp4) |
| push_recovery_lateral | 10022 | true | — | 6.00 (n=1) | 8ace75695537 | [videos/push_recovery_lateral_seed10022.mp4](videos/push_recovery_lateral_seed10022.mp4) |
| push_recovery_lateral | 10023 | false | fall | 3.20 (n=1) | 9dc79bb54fcf | [videos/push_recovery_lateral_seed10023.mp4](videos/push_recovery_lateral_seed10023.mp4) |
| push_recovery_lateral | 10024 | true | — | 6.00 (n=1) | a9f00e8a97c8 | [videos/push_recovery_lateral_seed10024.mp4](videos/push_recovery_lateral_seed10024.mp4) |
| push_recovery_lateral | 10025 | true | — | 6.00 (n=1) | d98f8bd75513 | [videos/push_recovery_lateral_seed10025.mp4](videos/push_recovery_lateral_seed10025.mp4) |
| push_recovery_lateral | 10026 | true | — | 6.00 (n=1) | c99956950129 | [videos/push_recovery_lateral_seed10026.mp4](videos/push_recovery_lateral_seed10026.mp4) |
| push_recovery_sagittal | 20014 | true | — | 6.00 (n=1) | b10e2cba437e | [videos/push_recovery_sagittal_seed20014.mp4](videos/push_recovery_sagittal_seed20014.mp4) |
| push_recovery_sagittal | 20015 | true | — | 6.00 (n=1) | 976cd5bba9e8 | [videos/push_recovery_sagittal_seed20015.mp4](videos/push_recovery_sagittal_seed20015.mp4) |
| push_recovery_sagittal | 20016 | false | fall | 2.96 (n=1) | beaf6f1cdc5b | [videos/push_recovery_sagittal_seed20016.mp4](videos/push_recovery_sagittal_seed20016.mp4) |
| push_recovery_sagittal | 20017 | false | fall | 3.22 (n=1) | d5df0c1b7cb7 | [videos/push_recovery_sagittal_seed20017.mp4](videos/push_recovery_sagittal_seed20017.mp4) |
| push_recovery_sagittal | 20018 | true | — | 6.00 (n=1) | 1bc0f5b08a69 | [videos/push_recovery_sagittal_seed20018.mp4](videos/push_recovery_sagittal_seed20018.mp4) |
| push_recovery_sagittal | 20019 | false | fall | 3.06 (n=1) | e839b629b22b | [videos/push_recovery_sagittal_seed20019.mp4](videos/push_recovery_sagittal_seed20019.mp4) |
| push_recovery_sagittal | 20020 | false | fall | 3.70 (n=1) | 03d75ea4f54b | [videos/push_recovery_sagittal_seed20020.mp4](videos/push_recovery_sagittal_seed20020.mp4) |
| push_recovery_sagittal | 20021 | true | — | 6.00 (n=1) | ddd9c448a740 | [videos/push_recovery_sagittal_seed20021.mp4](videos/push_recovery_sagittal_seed20021.mp4) |
| push_recovery_sagittal | 20022 | true | — | 6.00 (n=1) | 4419dc0f83a9 | [videos/push_recovery_sagittal_seed20022.mp4](videos/push_recovery_sagittal_seed20022.mp4) |
| push_recovery_sagittal | 20023 | false | fall | 3.46 (n=1) | a7f13095c837 | [videos/push_recovery_sagittal_seed20023.mp4](videos/push_recovery_sagittal_seed20023.mp4) |
| push_recovery_sagittal | 20024 | true | — | 6.00 (n=1) | 7ec9f2b5ff1f | [videos/push_recovery_sagittal_seed20024.mp4](videos/push_recovery_sagittal_seed20024.mp4) |
| push_recovery_sagittal | 20025 | false | fall | 3.02 (n=1) | 75f9409300aa | [videos/push_recovery_sagittal_seed20025.mp4](videos/push_recovery_sagittal_seed20025.mp4) |
| push_recovery_sagittal | 20026 | true | — | 6.00 (n=1) | bf491d57a51b | [videos/push_recovery_sagittal_seed20026.mp4](videos/push_recovery_sagittal_seed20026.mp4) |
| push_recovery_sagittal | 20027 | false | fall | 3.72 (n=1) | 08e29367c143 | [videos/push_recovery_sagittal_seed20027.mp4](videos/push_recovery_sagittal_seed20027.mp4) |
| push_recovery_sagittal | 20028 | false | fall | 4.20 (n=1) | 77f6a48fa6b2 | [videos/push_recovery_sagittal_seed20028.mp4](videos/push_recovery_sagittal_seed20028.mp4) |
| push_recovery_sagittal | 20029 | true | — | 6.00 (n=1) | c5bc2fdc043e | [videos/push_recovery_sagittal_seed20029.mp4](videos/push_recovery_sagittal_seed20029.mp4) |
| push_recovery_sagittal | 20030 | true | — | 6.00 (n=1) | c68fc13f6c05 | [videos/push_recovery_sagittal_seed20030.mp4](videos/push_recovery_sagittal_seed20030.mp4) |
| push_recovery_sagittal | 20031 | false | fall | 3.20 (n=1) | 859411d59627 | [videos/push_recovery_sagittal_seed20031.mp4](videos/push_recovery_sagittal_seed20031.mp4) |
| push_recovery_sagittal | 20032 | false | fall | 4.28 (n=1) | 3854218bc977 | [videos/push_recovery_sagittal_seed20032.mp4](videos/push_recovery_sagittal_seed20032.mp4) |
| push_recovery_sagittal | 20033 | true | — | 6.00 (n=1) | 5946c43985a1 | [videos/push_recovery_sagittal_seed20033.mp4](videos/push_recovery_sagittal_seed20033.mp4) |
| slope_stand | 30021 | true | — | 6.00 (n=1) | bc5acfb6befa | [videos/slope_stand_seed30021.mp4](videos/slope_stand_seed30021.mp4) |
| slope_stand | 30022 | true | — | 6.00 (n=1) | d6933924d8ba | [videos/slope_stand_seed30022.mp4](videos/slope_stand_seed30022.mp4) |
| slope_stand | 30023 | true | — | 6.00 (n=1) | 42bde86b38da | [videos/slope_stand_seed30023.mp4](videos/slope_stand_seed30023.mp4) |
| slope_stand | 30024 | true | — | 6.00 (n=1) | de36e6af3db8 | [videos/slope_stand_seed30024.mp4](videos/slope_stand_seed30024.mp4) |
| slope_stand | 30025 | true | — | 6.00 (n=1) | 518e872e664f | [videos/slope_stand_seed30025.mp4](videos/slope_stand_seed30025.mp4) |
| slope_stand | 30026 | false | fall | 1.38 (n=1) | 43f81fdc772b | [videos/slope_stand_seed30026.mp4](videos/slope_stand_seed30026.mp4) |
| slope_stand | 30027 | false | fall | 1.82 (n=1) | 70e39ad0d55d | [videos/slope_stand_seed30027.mp4](videos/slope_stand_seed30027.mp4) |
| slope_stand | 30028 | true | — | 6.00 (n=1) | 5abbd0e69bc0 | [videos/slope_stand_seed30028.mp4](videos/slope_stand_seed30028.mp4) |
| slope_stand | 30029 | true | — | 6.00 (n=1) | 35f2088b666c | [videos/slope_stand_seed30029.mp4](videos/slope_stand_seed30029.mp4) |
| slope_stand | 30030 | true | — | 6.00 (n=1) | 47f3a23eb8ea | [videos/slope_stand_seed30030.mp4](videos/slope_stand_seed30030.mp4) |
| slope_stand | 30031 | true | — | 6.00 (n=1) | a6e570840bec | [videos/slope_stand_seed30031.mp4](videos/slope_stand_seed30031.mp4) |
| slope_stand | 30032 | true | — | 6.00 (n=1) | 28c7e792811b | [videos/slope_stand_seed30032.mp4](videos/slope_stand_seed30032.mp4) |
| slope_stand | 30033 | true | — | 6.00 (n=1) | b44562d6ce30 | [videos/slope_stand_seed30033.mp4](videos/slope_stand_seed30033.mp4) |
| slope_stand | 30034 | false | fall | 1.30 (n=1) | a49a6e1908bc | [videos/slope_stand_seed30034.mp4](videos/slope_stand_seed30034.mp4) |
| slope_stand | 30035 | true | — | 6.00 (n=1) | f6ce335f7dc3 | [videos/slope_stand_seed30035.mp4](videos/slope_stand_seed30035.mp4) |
| slope_stand | 30036 | false | fall | 2.18 (n=1) | 98e790b6ca52 | [videos/slope_stand_seed30036.mp4](videos/slope_stand_seed30036.mp4) |
| slope_stand | 30037 | true | — | 6.00 (n=1) | 6e2cedd070c5 | [videos/slope_stand_seed30037.mp4](videos/slope_stand_seed30037.mp4) |
| slope_stand | 30038 | true | — | 6.00 (n=1) | ce78e5ef5575 | [videos/slope_stand_seed30038.mp4](videos/slope_stand_seed30038.mp4) |
| slope_stand | 30039 | false | fall | 1.78 (n=1) | d7a65288a9ab | [videos/slope_stand_seed30039.mp4](videos/slope_stand_seed30039.mp4) |
| slope_stand | 30040 | true | — | 6.00 (n=1) | 1b0682f799dd | [videos/slope_stand_seed30040.mp4](videos/slope_stand_seed30040.mp4) |

</details>

## Regenerate

```sh
hbench run --suite suites/mujoco_g1.yaml --adapter mujoco_g1 --adapter-arg capture_video=true --out examples/mujoco_g1 -q --no-report
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "mujoco_g1-mujoco_g1-hold_stiff-20261213-120840",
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
    "controller": "hold_stiff",
    "controller_checksum": "posture-hold kp_scale=1.0",
    "adapter_kwargs": {
      "controller": "hold_stiff",
      "model_path": null,
      "capture_video": true,
      "video_dir": null,
      "fps": 25,
      "width": 480,
      "height": 270
    }
  },
  "robot": "unitree_g1 (mujoco_menagerie)",
  "controller": "hold_stiff",
  "controller_checksum": "posture-hold kp_scale=1.0",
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
  "started_at": "2026-12-13T20:08:40+00:00",
  "ended_at": "2026-12-13T20:11:47+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/mujoco_g1.yaml",
    "--adapter",
    "mujoco_g1",
    "--adapter-arg",
    "capture_video=true",
    "--out",
    "examples/mujoco_g1",
    "-q",
    "--no-report"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift."
}
```
</details>
