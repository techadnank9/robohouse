# Humanoid benchmark — g1_real

Robot: unitree_g1 12-dof (MuJoCo) · Controller: real_walk_0.3 · Suite: g1_real · Run: g1_real-g1_real-real_walk_0.3-20261213-155012 · Date: 2026-12-13T23:50:12+00:00

15/15 reproduced exactly (n=15)

## Overall score

100.0% [mean Wilson bounds 56.6%, 100.0%] (n=3 measured tasks; n=15 trials; n=3 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## mobility

100.0% [mean Wilson bounds 56.6%, 100.0%] (n=3 measured tasks; n=15 trials; n=3 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| step_in_place | n=5 | 100.0% [56.6%, 100.0%] (n=5) | 10.00 (10.00–10.00; n=5) | 0.00 (n=5) | hbench real-robot protocol (not in NIST list) | provisional |
| walk_slow | n=5 | 100.0% [56.6%, 100.0%] (n=5) | 6.00 (6.00–6.00; n=5) | 0.00 (n=5) | hbench real-robot protocol (not in NIST list) | provisional |
| walk_forward | n=5 | 100.0% [56.6%, 100.0%] (n=5) | 6.00 (6.00–6.00; n=5) | 0.00 (n=5) | hbench real-robot protocol (not in NIST list) | provisional |


## Failure breakdown

No failures (n=15 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| step_in_place | 0.036 (p99 max 0.063) | 0.196 | 4,312 vs 50.0 required | 86.2× | n=5 |
| walk_slow | 0.037 (p99 max 0.049) | 0.192 | 4,380 vs 50.0 required | 87.6× | n=5 |
| walk_forward | 0.035 (p99 max 0.046) | 0.192 | 4,411 vs 50.0 required | 88.2× | n=5 |

Run throughput: 10.793 trials/s with 1 worker(s), 15 trials in 1.39 s.


<details><summary>Per-trial observations (n=15)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| step_in_place | 0 | true | — | 10.00 (n=1) | 7de0b4bd49f7 | [videos/step_in_place_000.svg](videos/step_in_place_000.svg) |
| step_in_place | 1 | true | — | 10.00 (n=1) | 896236b0d282 | [videos/step_in_place_001.svg](videos/step_in_place_001.svg) |
| step_in_place | 2 | true | — | 10.00 (n=1) | 7f34fbeae5ca | [videos/step_in_place_002.svg](videos/step_in_place_002.svg) |
| step_in_place | 3 | true | — | 10.00 (n=1) | d9351281b384 | [videos/step_in_place_003.svg](videos/step_in_place_003.svg) |
| step_in_place | 4 | true | — | 10.00 (n=1) | e0d0838ebe47 | [videos/step_in_place_004.svg](videos/step_in_place_004.svg) |
| walk_slow | 10007 | true | — | 6.00 (n=1) | a20119e45fe1 | [videos/walk_slow_000.svg](videos/walk_slow_000.svg) |
| walk_slow | 10008 | true | — | 6.00 (n=1) | 6ff3888cca6b | [videos/walk_slow_001.svg](videos/walk_slow_001.svg) |
| walk_slow | 10009 | true | — | 6.00 (n=1) | 398b4d302c49 | [videos/walk_slow_002.svg](videos/walk_slow_002.svg) |
| walk_slow | 10010 | true | — | 6.00 (n=1) | b9b2a6ee2778 | [videos/walk_slow_003.svg](videos/walk_slow_003.svg) |
| walk_slow | 10011 | true | — | 6.00 (n=1) | 4652810ea47b | [videos/walk_slow_004.svg](videos/walk_slow_004.svg) |
| walk_forward | 20014 | true | — | 6.00 (n=1) | 385e47e2e112 | [videos/walk_forward_000.svg](videos/walk_forward_000.svg) |
| walk_forward | 20015 | true | — | 6.00 (n=1) | 4f814af5e556 | [videos/walk_forward_001.svg](videos/walk_forward_001.svg) |
| walk_forward | 20016 | true | — | 6.00 (n=1) | 81e5cd924b5c | [videos/walk_forward_002.svg](videos/walk_forward_002.svg) |
| walk_forward | 20017 | true | — | 6.00 (n=1) | 2271745c30cc | [videos/walk_forward_003.svg](videos/walk_forward_003.svg) |
| walk_forward | 20018 | true | — | 6.00 (n=1) | b18515764f37 | [videos/walk_forward_004.svg](videos/walk_forward_004.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_real.yaml --adapter g1_real --out examples/g1_real -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_real-g1_real-real_walk_0.3-20261213-155012",
  "suite": {
    "name": "g1_real",
    "path": "suites/g1_real.yaml",
    "sha256": "08d23edd8d0ca5d3126d44c57bc821aebcf4410788ab52bd80d00b06c1806077",
    "n_tasks": 3,
    "trials_per_task": 5
  },
  "adapter": {
    "name": "g1_real",
    "sim": "mujoco (g1_real sim backend)",
    "physical": false,
    "robot": "unitree_g1 12-dof (MuJoCo)",
    "fixed_dt": 0.02,
    "controller": "real_walk_0.3",
    "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
    "controller_note": "Unitree pretrained walking policy via deploy_real logic, vx cap 0.5 m/s",
    "safety": {
      "tilt_limit_deg": 40.0,
      "vx_cap_mps": 0.5,
      "trial_cap_s": 10.0,
      "operator_gates": "START to stand, A per trial, B/stick abort, SELECT damping"
    },
    "enhanced_determinism": "MuJoCo + single-thread torch",
    "adapter_kwargs": {
      "backend": "sim",
      "net": "",
      "controller": "real_walk_0.3",
      "allow_motion": false,
      "tilt_limit_deg": 40.0,
      "confirm": true
    }
  },
  "robot": "unitree_g1 12-dof (MuJoCo)",
  "controller": "real_walk_0.3",
  "controller_checksum": "motion.pt sha256 cf668f75b90d1abf",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": "MuJoCo + single-thread torch"
  },
  "seeds": {
    "base_seed": 0,
    "trials_per_task": 5,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "step_in_place": [
        0,
        1,
        2,
        3,
        4
      ],
      "walk_slow": [
        10007,
        10008,
        10009,
        10010,
        10011
      ],
      "walk_forward": [
        20014,
        20015,
        20016,
        20017,
        20018
      ]
    }
  },
  "git": {
    "commit": "bd0657e84ee052bb7e5059dd9ae1a3ccdc447cfd",
    "dirty": true
  },
  "platform": {
    "os": "Darwin 27.0.0",
    "machine": "arm64",
    "cpu": "Apple M2",
    "gpu": "Apple arm64 integrated",
    "python": "3.10.20"
  },
  "packages": {
    "hbench": "0.1.0",
    "pyyaml": "6.0.4",
    "numpy": "2.2.6",
    "torch": "2.14.1"
  },
  "started_at": "2026-12-13T23:50:12+00:00",
  "ended_at": "2026-12-13T23:50:13+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_real.yaml",
    "--adapter",
    "g1_real",
    "--out",
    "examples/g1_real",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 1,
    "trials": 15,
    "wall_s": 1.39,
    "trials_per_s": 10.793
  }
}
```
</details>
