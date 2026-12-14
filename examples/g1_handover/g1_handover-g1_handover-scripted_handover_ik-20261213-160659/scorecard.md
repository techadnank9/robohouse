# Humanoid benchmark — g1_handover

Robot: unitree_g1 29-dof + hands (MuJoCo) · Controller: scripted_handover_ik · Suite: g1_handover · Run: g1_handover-g1_handover-scripted_handover_ik-20261213-160659 · Date: 2026-12-14T00:06:59+00:00

5/5 reproduced exactly (n=5)

## Overall score

100.0% [mean Wilson bounds 56.6%, 100.0%] (n=1 measured tasks; n=5 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 56.6%, 100.0%] (n=1 measured tasks; n=5 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| drink_handover | n=5 | 100.0% [56.6%, 100.0%] (n=5) | 10.24 (10.24–10.24; n=5) | 0.00 (n=5) | hbench real-robot protocol (hand-over; not in NIST list) | provisional |


## Failure breakdown

No failures (n=5 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| drink_handover | nan (p99 max 0.000) | nan | nan vs — required | nan× | n=5 |

Run throughput: 3.123 trials/s with 1 worker(s), 5 trials in 1.601 s.


<details><summary>Per-trial observations (n=5)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| drink_handover | 0 | true | — | 10.24 (n=1) | 8d90b376de72 | — |
| drink_handover | 1 | true | — | 10.24 (n=1) | 8d90b376de72 | — |
| drink_handover | 2 | true | — | 10.24 (n=1) | 8d90b376de72 | — |
| drink_handover | 3 | true | — | 10.24 (n=1) | 8d90b376de72 | — |
| drink_handover | 4 | true | — | 10.24 (n=1) | 8d90b376de72 | — |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_handover.yaml --adapter g1_handover --out examples/g1_handover -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_handover-g1_handover-scripted_handover_ik-20261213-160659",
  "suite": {
    "name": "g1_handover",
    "path": "suites/g1_handover.yaml",
    "sha256": "df6fddc7f7362037bbda8bd223590f001b0049ce6a3feb88392d0d50af068ee6",
    "n_tasks": 1,
    "trials_per_task": 5
  },
  "adapter": {
    "name": "g1_handover",
    "sim": "mujoco (G1 with hands, base held)",
    "physical": false,
    "robot": "unitree_g1 29-dof + hands (MuJoCo)",
    "fixed_dt": 0.02,
    "controller": "scripted_handover_ik",
    "controller_checksum": "[('grasp', [-0.3057, -0.138, -0.0831, 0.7799, 0.0102, 0.0321, -0",
    "controller_note": "IK waypoints played back at capped joint speed; arm only via rt/arm_sdk; operator-scored",
    "safety": {
      "max_joint_speed_rad_s": 0.5,
      "kp": 60.0,
      "kd": 1.5,
      "hand": "none"
    },
    "waypoints": {
      "pre_grasp": [
        0.2152,
        -0.0851,
        -0.0438,
        0.3793,
        0.0028,
        -0.2709,
        -0.015
      ],
      "grasp": [
        -0.3057,
        -0.138,
        -0.0831,
        0.7799,
        0.0102,
        0.0321,
        -0.0253
      ],
      "lift": [
        -0.1356,
        -0.146,
        -0.0788,
        0.3454,
        0.0059,
        -0.2298,
        -0.0296
      ],
      "handover": [
        -0.7469,
        -0.04,
        0.0352,
        0.5715,
        -0.0077,
        -0.0312,
        0.0073
      ],
      "retract": [
        0.4014,
        -0.144,
        -0.0684,
        0.061,
        0.019,
        -0.4348,
        -0.0163
      ]
    },
    "adapter_kwargs": {
      "backend": "sim",
      "net": "",
      "hand": "none",
      "allow_motion": false,
      "max_joint_speed": 0.5,
      "hold_timeout_s": 20.0,
      "confirm": true
    }
  },
  "robot": "unitree_g1 29-dof + hands (MuJoCo)",
  "controller": "scripted_handover_ik",
  "controller_checksum": "[('grasp', [-0.3057, -0.138, -0.0831, 0.7799, 0.0102, 0.0321, -0",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": null
  },
  "seeds": {
    "base_seed": 0,
    "trials_per_task": 5,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "drink_handover": [
        0,
        1,
        2,
        3,
        4
      ]
    }
  },
  "git": {
    "commit": "1af47cfd126bb05ea2b71a4428fe9def94797cad",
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
  "started_at": "2026-12-14T00:06:59+00:00",
  "ended_at": "2026-12-14T00:07:00+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_handover.yaml",
    "--adapter",
    "g1_handover",
    "--out",
    "examples/g1_handover",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 1,
    "trials": 5,
    "wall_s": 1.601,
    "trials_per_s": 3.123
  }
}
```
</details>
