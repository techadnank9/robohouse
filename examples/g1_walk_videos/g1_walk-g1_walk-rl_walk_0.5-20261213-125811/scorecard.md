# Humanoid benchmark — g1_walk

Robot: unitree_g1 12-dof (unitree_rl_gym) · Controller: rl_walk_0.5 · Suite: g1_walk · Run: g1_walk-g1_walk-rl_walk_0.5-20261213-125811 · Date: 2026-12-13T20:58:11+00:00

15/15 reproduced exactly (n=15)

## Overall score

93.3% [mean Wilson bounds 39.2%, 98.8%] (n=5 measured tasks; n=15 trials; n=5 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

93.3% [mean Wilson bounds 39.2%, 98.8%] (n=5 measured tasks; n=15 trials; n=5 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| walk_flat | n=3 | 100.0% [43.8%, 100.0%] (n=3) | 6.66 (6.65–6.66; n=3) | 0.00 (n=3) | hbench control task (not in NIST list) | provisional |
| curb_step | n=3 | 100.0% [43.8%, 100.0%] (n=3) | 6.92 (6.84–7.09; n=3) | 0.00 (n=3) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| ramp_traverse | n=3 | 100.0% [43.8%, 100.0%] (n=3) | 11.16 (10.20–12.42; n=3) | 0.00 (n=3) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| step_field | n=3 | 66.7% [20.8%, 93.9%] (n=3) | 7.01 (7.00–7.01; n=2) | 0.33 (n=3) | https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark | provisional |
| walk_push | n=3 | 100.0% [43.8%, 100.0%] (n=3) | 7.12 (7.00–7.12; n=3) | 0.00 (n=3) | hbench (disturbance rejection while walking; not in NIST list) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| fall | 1 (n=15 trials) |


<details><summary>Per-trial observations (n=15)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| walk_flat | 0 | true | — | 6.66 (n=1) | f22a1b780c8f | [videos/walk_flat_seed0.mp4](videos/walk_flat_seed0.mp4) |
| walk_flat | 1 | true | — | 6.64 (n=1) | 9a37a48e7950 | [videos/walk_flat_seed1.mp4](videos/walk_flat_seed1.mp4) |
| walk_flat | 2 | true | — | 6.66 (n=1) | 0313f124dcab | [videos/walk_flat_seed2.mp4](videos/walk_flat_seed2.mp4) |
| curb_step | 10007 | true | — | 6.76 (n=1) | 7b0868835f61 | [videos/curb_step_seed10007.mp4](videos/curb_step_seed10007.mp4) |
| curb_step | 10008 | true | — | 6.92 (n=1) | 647c7c75c3d5 | [videos/curb_step_seed10008.mp4](videos/curb_step_seed10008.mp4) |
| curb_step | 10009 | true | — | 7.26 (n=1) | 7101585123b2 | [videos/curb_step_seed10009.mp4](videos/curb_step_seed10009.mp4) |
| ramp_traverse | 20014 | true | — | 13.68 (n=1) | 2d3ab3112929 | [videos/ramp_traverse_seed20014.mp4](videos/ramp_traverse_seed20014.mp4) |
| ramp_traverse | 20015 | true | — | 9.24 (n=1) | 505ef5caed98 | [videos/ramp_traverse_seed20015.mp4](videos/ramp_traverse_seed20015.mp4) |
| ramp_traverse | 20016 | true | — | 11.16 (n=1) | 906711072d92 | [videos/ramp_traverse_seed20016.mp4](videos/ramp_traverse_seed20016.mp4) |
| step_field | 30021 | false | fall | 11.90 (n=1) | bdb97049adef | [videos/step_field_seed30021.mp4](videos/step_field_seed30021.mp4) |
| step_field | 30022 | true | — | 7.02 (n=1) | a270bda2a4ef | [videos/step_field_seed30022.mp4](videos/step_field_seed30022.mp4) |
| step_field | 30023 | true | — | 7.00 (n=1) | 94b05ab9462c | [videos/step_field_seed30023.mp4](videos/step_field_seed30023.mp4) |
| walk_push | 40028 | true | — | 7.12 (n=1) | c453e15fcd47 | [videos/walk_push_seed40028.mp4](videos/walk_push_seed40028.mp4) |
| walk_push | 40029 | true | — | 7.12 (n=1) | 4074ec689bd2 | [videos/walk_push_seed40029.mp4](videos/walk_push_seed40029.mp4) |
| walk_push | 40030 | true | — | 6.88 (n=1) | cd978556e744 | [videos/walk_push_seed40030.mp4](videos/walk_push_seed40030.mp4) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_walk.yaml --adapter g1_walk --trials 3 --adapter-arg capture_video=true --out examples/g1_walk_videos -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_walk-g1_walk-rl_walk_0.5-20261213-125811",
  "suite": {
    "name": "g1_walk",
    "path": "suites/g1_walk.yaml",
    "sha256": "fdd30ca5eee090e8f47268c1ece1d35f8293871be7a8db1ba16545adc275bc10",
    "n_tasks": 5,
    "trials_per_task": 3
  },
  "adapter": {
    "name": "g1_walk",
    "sim": "mujoco",
    "sim_version": "4.1.0",
    "robot": "unitree_g1 12-dof (unitree_rl_gym)",
    "model_sha256": "747ede40aa726b7352bae8353e95d0d0f908cec2257a27cbd78bc6e5a2d5a314",
    "fixed_dt": 0.02,
    "physics_dt": 0.002,
    "torch_version": "2.15.0",
    "torch_threads": 1,
    "enhanced_determinism": "MuJoCo + single-thread torch CPU, same machine",
    "controller": "rl_walk_0.5",
    "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
    "controller_note": "Unitree pretrained RL walking policy, commanded vx=0.5 m/s",
    "adapter_kwargs": {
      "controller": "rl_walk_0.5",
      "capture_video": true,
      "video_dir": null,
      "fps": 25,
      "width": 480,
      "height": 270
    }
  },
  "robot": "unitree_g1 12-dof (unitree_rl_gym)",
  "controller": "rl_walk_0.5",
  "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": "MuJoCo + single-thread torch CPU, same machine"
  },
  "seeds": {
    "base_seed": 0,
    "trials_per_task": 3,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "walk_flat": [
        0,
        1,
        2
      ],
      "curb_step": [
        10007,
        10008,
        10009
      ],
      "ramp_traverse": [
        20014,
        20015,
        20016
      ],
      "step_field": [
        30021,
        30022,
        30023
      ],
      "walk_push": [
        40028,
        40029,
        40030
      ]
    }
  },
  "git": {
    "commit": "5537a8b16ade387546a6503c651d2450b6b40c86",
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
    "numpy": "2.5.5",
    "torch": "2.15.0"
  },
  "started_at": "2026-12-13T20:58:11+00:00",
  "ended_at": "2026-12-13T21:00:02+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_walk.yaml",
    "--adapter",
    "g1_walk",
    "--trials",
    "3",
    "--adapter-arg",
    "capture_video=true",
    "--out",
    "examples/g1_walk_videos",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift."
}
```
</details>
