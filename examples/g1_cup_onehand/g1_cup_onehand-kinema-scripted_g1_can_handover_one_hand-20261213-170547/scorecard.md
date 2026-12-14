# Humanoid benchmark — g1_cup_onehand

Robot: g1 · Controller: scripted_g1_can_handover_one_hand · Suite: g1_cup_onehand · Run: g1_cup_onehand-kinema-scripted_g1_can_handover_one_hand-20261213-170547 · Date: 2026-12-14T01:05:47+00:00

50/50 reproduced exactly (n=50)

## Overall score

44.0% [mean Wilson bounds 31.2%, 57.7%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

44.0% [mean Wilson bounds 31.2%, 57.7%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| cup_onehand_g1 | n=50 | 44.0% [31.2%, 57.7%] (n=50) | 1.88 (1.86–2.18; n=22) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 28 (n=50 trials) |


## Failure gallery

28 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| cup_onehand_g1 | 0.109 (p99 max 0.274) | 3.643 | 267 vs 50.0 required | 5.3× | n=50 |

Run throughput: 2.918 trials/s with 4 worker(s), 50 trials in 17.136 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| cup_onehand_g1 | 42000126 | true | — | 1.88 (n=1) | 0dab824a5d9b | [videos/cup_onehand_g1_000.svg](videos/cup_onehand_g1_000.svg) |
| cup_onehand_g1 | 42000127 | true | — | 3.64 (n=1) | 7bfadf48e474 | [videos/cup_onehand_g1_001.svg](videos/cup_onehand_g1_001.svg) |
| cup_onehand_g1 | 42000130 | true | — | 1.86 (n=1) | 2c93c7d910e1 | [videos/cup_onehand_g1_004.svg](videos/cup_onehand_g1_004.svg) |
| cup_onehand_g1 | 42000128 | false | timeout | 8.00 (n=1) | 30d6df43ab5a | [videos/cup_onehand_g1_002.svg](videos/cup_onehand_g1_002.svg) |
| cup_onehand_g1 | 42000132 | true | — | 2.02 (n=1) | b8523c42d78e | [videos/cup_onehand_g1_006.svg](videos/cup_onehand_g1_006.svg) |
| cup_onehand_g1 | 42000129 | false | timeout | 8.00 (n=1) | 990611e05d90 | [videos/cup_onehand_g1_003.svg](videos/cup_onehand_g1_003.svg) |
| cup_onehand_g1 | 42000131 | false | timeout | 8.00 (n=1) | 5ec32b6f8f86 | [videos/cup_onehand_g1_005.svg](videos/cup_onehand_g1_005.svg) |
| cup_onehand_g1 | 42000136 | true | — | 2.28 (n=1) | e2623dbb6c99 | [videos/cup_onehand_g1_010.svg](videos/cup_onehand_g1_010.svg) |
| cup_onehand_g1 | 42000134 | false | timeout | 8.00 (n=1) | 98348005aa1e | [videos/cup_onehand_g1_008.svg](videos/cup_onehand_g1_008.svg) |
| cup_onehand_g1 | 42000133 | false | timeout | 8.00 (n=1) | f85d7aad2562 | [videos/cup_onehand_g1_007.svg](videos/cup_onehand_g1_007.svg) |
| cup_onehand_g1 | 42000135 | false | timeout | 8.00 (n=1) | 5e5e71c5e48f | [videos/cup_onehand_g1_009.svg](videos/cup_onehand_g1_009.svg) |
| cup_onehand_g1 | 42000138 | true | — | 1.74 (n=1) | 5067a7c681f2 | [videos/cup_onehand_g1_012.svg](videos/cup_onehand_g1_012.svg) |
| cup_onehand_g1 | 42000137 | true | — | 1.94 (n=1) | 879968ebc4dd | [videos/cup_onehand_g1_011.svg](videos/cup_onehand_g1_011.svg) |
| cup_onehand_g1 | 42000141 | true | — | 1.82 (n=1) | 10a17f8d496f | [videos/cup_onehand_g1_015.svg](videos/cup_onehand_g1_015.svg) |
| cup_onehand_g1 | 42000142 | true | — | 2.20 (n=1) | 81bfa41e38c5 | [videos/cup_onehand_g1_016.svg](videos/cup_onehand_g1_016.svg) |
| cup_onehand_g1 | 42000143 | true | — | 1.92 (n=1) | f982fd07f99d | [videos/cup_onehand_g1_017.svg](videos/cup_onehand_g1_017.svg) |
| cup_onehand_g1 | 42000139 | false | timeout | 8.00 (n=1) | e3333afb10a7 | [videos/cup_onehand_g1_013.svg](videos/cup_onehand_g1_013.svg) |
| cup_onehand_g1 | 42000140 | false | timeout | 8.00 (n=1) | 49e3bead6266 | [videos/cup_onehand_g1_014.svg](videos/cup_onehand_g1_014.svg) |
| cup_onehand_g1 | 42000144 | false | timeout | 8.00 (n=1) | b0b1b2b52f81 | [videos/cup_onehand_g1_018.svg](videos/cup_onehand_g1_018.svg) |
| cup_onehand_g1 | 42000145 | false | timeout | 8.00 (n=1) | 984a05fbf210 | [videos/cup_onehand_g1_019.svg](videos/cup_onehand_g1_019.svg) |
| cup_onehand_g1 | 42000146 | false | timeout | 8.00 (n=1) | 40377b629e47 | [videos/cup_onehand_g1_020.svg](videos/cup_onehand_g1_020.svg) |
| cup_onehand_g1 | 42000147 | false | timeout | 8.00 (n=1) | 9cd9ef8ab756 | [videos/cup_onehand_g1_021.svg](videos/cup_onehand_g1_021.svg) |
| cup_onehand_g1 | 42000150 | true | — | 1.88 (n=1) | 9698d320b4e9 | [videos/cup_onehand_g1_024.svg](videos/cup_onehand_g1_024.svg) |
| cup_onehand_g1 | 42000148 | false | timeout | 8.00 (n=1) | c43ed41aabf4 | [videos/cup_onehand_g1_022.svg](videos/cup_onehand_g1_022.svg) |
| cup_onehand_g1 | 42000149 | false | timeout | 8.00 (n=1) | 04ecfe9c80ed | [videos/cup_onehand_g1_023.svg](videos/cup_onehand_g1_023.svg) |
| cup_onehand_g1 | 42000151 | false | timeout | 8.00 (n=1) | 99900f999374 | [videos/cup_onehand_g1_025.svg](videos/cup_onehand_g1_025.svg) |
| cup_onehand_g1 | 42000154 | true | — | 1.86 (n=1) | 9542bf760a67 | [videos/cup_onehand_g1_028.svg](videos/cup_onehand_g1_028.svg) |
| cup_onehand_g1 | 42000152 | false | timeout | 8.00 (n=1) | d4e1a556bf2b | [videos/cup_onehand_g1_026.svg](videos/cup_onehand_g1_026.svg) |
| cup_onehand_g1 | 42000155 | true | — | 1.88 (n=1) | 2db0cf82bda9 | [videos/cup_onehand_g1_029.svg](videos/cup_onehand_g1_029.svg) |
| cup_onehand_g1 | 42000156 | true | — | 2.10 (n=1) | 913c1322bcf9 | [videos/cup_onehand_g1_030.svg](videos/cup_onehand_g1_030.svg) |
| cup_onehand_g1 | 42000153 | false | timeout | 8.00 (n=1) | ec50e48705fa | [videos/cup_onehand_g1_027.svg](videos/cup_onehand_g1_027.svg) |
| cup_onehand_g1 | 42000159 | true | — | 2.24 (n=1) | d09634582671 | [videos/cup_onehand_g1_033.svg](videos/cup_onehand_g1_033.svg) |
| cup_onehand_g1 | 42000161 | true | — | 1.86 (n=1) | 03c0171d1e85 | [videos/cup_onehand_g1_035.svg](videos/cup_onehand_g1_035.svg) |
| cup_onehand_g1 | 42000157 | false | timeout | 8.00 (n=1) | 4f7a316f0be9 | [videos/cup_onehand_g1_031.svg](videos/cup_onehand_g1_031.svg) |
| cup_onehand_g1 | 42000158 | false | timeout | 8.00 (n=1) | d16ad26ccda1 | [videos/cup_onehand_g1_032.svg](videos/cup_onehand_g1_032.svg) |
| cup_onehand_g1 | 42000160 | false | timeout | 8.00 (n=1) | d625116dff56 | [videos/cup_onehand_g1_034.svg](videos/cup_onehand_g1_034.svg) |
| cup_onehand_g1 | 42000165 | true | — | 1.82 (n=1) | acc50e0e889e | [videos/cup_onehand_g1_039.svg](videos/cup_onehand_g1_039.svg) |
| cup_onehand_g1 | 42000162 | false | timeout | 8.00 (n=1) | 58c9b5769b2a | [videos/cup_onehand_g1_036.svg](videos/cup_onehand_g1_036.svg) |
| cup_onehand_g1 | 42000163 | false | timeout | 8.00 (n=1) | 39b99cd4ded5 | [videos/cup_onehand_g1_037.svg](videos/cup_onehand_g1_037.svg) |
| cup_onehand_g1 | 42000167 | true | — | 2.38 (n=1) | 58cc4f53aac0 | [videos/cup_onehand_g1_041.svg](videos/cup_onehand_g1_041.svg) |
| cup_onehand_g1 | 42000164 | false | timeout | 8.00 (n=1) | eb352455f64d | [videos/cup_onehand_g1_038.svg](videos/cup_onehand_g1_038.svg) |
| cup_onehand_g1 | 42000168 | true | — | 1.86 (n=1) | 6ad0f4c3c057 | [videos/cup_onehand_g1_042.svg](videos/cup_onehand_g1_042.svg) |
| cup_onehand_g1 | 42000170 | true | — | 1.84 (n=1) | 72b28a8e1fc0 | [videos/cup_onehand_g1_044.svg](videos/cup_onehand_g1_044.svg) |
| cup_onehand_g1 | 42000169 | true | — | 2.46 (n=1) | a14767fe766b | [videos/cup_onehand_g1_043.svg](videos/cup_onehand_g1_043.svg) |
| cup_onehand_g1 | 42000171 | true | — | 1.80 (n=1) | 0f6d1a1f5b38 | [videos/cup_onehand_g1_045.svg](videos/cup_onehand_g1_045.svg) |
| cup_onehand_g1 | 42000166 | false | timeout | 8.00 (n=1) | 860fdd3a27ec | [videos/cup_onehand_g1_040.svg](videos/cup_onehand_g1_040.svg) |
| cup_onehand_g1 | 42000172 | false | timeout | 8.00 (n=1) | 394f81323831 | [videos/cup_onehand_g1_046.svg](videos/cup_onehand_g1_046.svg) |
| cup_onehand_g1 | 42000173 | false | timeout | 8.00 (n=1) | d8a2aea730f6 | [videos/cup_onehand_g1_047.svg](videos/cup_onehand_g1_047.svg) |
| cup_onehand_g1 | 42000174 | false | timeout | 8.00 (n=1) | 69030371416c | [videos/cup_onehand_g1_048.svg](videos/cup_onehand_g1_048.svg) |
| cup_onehand_g1 | 42000175 | false | timeout | 8.00 (n=1) | 1d8ca4a79990 | [videos/cup_onehand_g1_049.svg](videos/cup_onehand_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_cup_onehand.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_one --adapter-arg task_spec=nist_arena/cup_onehand_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=one_hand -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_cup_onehand-kinema-scripted_g1_can_handover_one_hand-20261213-170547",
  "suite": {
    "name": "g1_cup_onehand",
    "path": "suites/g1_cup_onehand.yaml",
    "sha256": "468673ffd3f7be2235218a31c43048c4bde3f51aee659dd36ac0e060e931971a",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/cup_onehand_g1/task.yaml",
    "task_spec_sha256": "b1de866a86153214231a9b1476898fc45efe2e355410a21725a730ad56d38594",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_one_hand",
    "controller_checksum": "486aec3a28089a68455754b841ba2214373ba40a56d38ebf12246c7473e73699",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/cup_onehand_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode one_hand",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_one_hand",
  "controller_checksum": "486aec3a28089a68455754b841ba2214373ba40a56d38ebf12246c7473e73699",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": null
  },
  "seeds": {
    "base_seed": 42,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "cup_onehand_g1": [
        42000126,
        42000127,
        42000128,
        42000129,
        42000130,
        42000131,
        42000132,
        42000133,
        42000134,
        42000135,
        42000136,
        42000137,
        42000138,
        42000139,
        42000140,
        42000141,
        42000142,
        42000143,
        42000144,
        42000145,
        42000146,
        42000147,
        42000148,
        42000149,
        42000150,
        42000151,
        42000152,
        42000153,
        42000154,
        42000155,
        42000156,
        42000157,
        42000158,
        42000159,
        42000160,
        42000161,
        42000162,
        42000163,
        42000164,
        42000165,
        42000166,
        42000167,
        42000168,
        42000169,
        42000170,
        42000171,
        42000172,
        42000173,
        42000174,
        42000175
      ]
    }
  },
  "git": {
    "commit": "d00e328997e926cc896e14abea0b9cd65f87fe14",
    "dirty": true
  },
  "platform": {
    "os": "Darwin 25.6.0",
    "machine": "arm64",
    "cpu": "Apple M4",
    "gpu": "Apple arm64 integrated",
    "python": "3.12.8"
  },
  "packages": {
    "hbench": "0.1.0",
    "pyyaml": "6.0.4",
    "numpy": "2.5.5"
  },
  "started_at": "2026-12-14T01:05:47+00:00",
  "ended_at": "2026-12-14T01:06:04+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_cup_onehand.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_one",
    "--adapter-arg",
    "task_spec=nist_arena/cup_onehand_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=one_hand",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 17.136,
    "trials_per_s": 2.918
  }
}
```
</details>
