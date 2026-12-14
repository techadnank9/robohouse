# Humanoid benchmark — g1_can_give_heldout

Robot: g1 · Controller: scripted_g1_can_handover_give · Suite: g1_can_give_heldout · Run: g1_can_give_heldout-kinema-scripted_g1_can_handover_give-20261213-175638 · Date: 2026-12-14T01:56:38+00:00

50/50 reproduced exactly (n=50)

## Overall score

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

100.0% [mean Wilson bounds 92.9%, 100.0%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_give_g1 | n=50 | 100.0% [92.9%, 100.0%] (n=50) | 7.70 (6.83–7.72; n=50) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

No failures (n=50 trials).

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_give_g1 | 0.199 (p99 max 0.304) | 2.645 | 352 vs 50.0 required | 7.0× | n=50 |

Run throughput: 3.049 trials/s with 4 worker(s), 50 trials in 16.399 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_give_g1 | 43000130 | true | — | 7.72 (n=1) | b0f5a335ab6a | [videos/can_give_g1_001.svg](videos/can_give_g1_001.svg) |
| can_give_g1 | 43000129 | true | — | 7.70 (n=1) | 15e7c8c0d7b7 | [videos/can_give_g1_000.svg](videos/can_give_g1_000.svg) |
| can_give_g1 | 43000131 | true | — | 7.76 (n=1) | d8e41bc7dec7 | [videos/can_give_g1_002.svg](videos/can_give_g1_002.svg) |
| can_give_g1 | 43000132 | true | — | 7.76 (n=1) | b906832ef00d | [videos/can_give_g1_003.svg](videos/can_give_g1_003.svg) |
| can_give_g1 | 43000134 | true | — | 6.84 (n=1) | 2b8202ad8a76 | [videos/can_give_g1_005.svg](videos/can_give_g1_005.svg) |
| can_give_g1 | 43000135 | true | — | 6.82 (n=1) | 0cf7b8660951 | [videos/can_give_g1_006.svg](videos/can_give_g1_006.svg) |
| can_give_g1 | 43000133 | true | — | 7.72 (n=1) | 61eacd2beba8 | [videos/can_give_g1_004.svg](videos/can_give_g1_004.svg) |
| can_give_g1 | 43000136 | true | — | 7.72 (n=1) | 121dfde1be90 | [videos/can_give_g1_007.svg](videos/can_give_g1_007.svg) |
| can_give_g1 | 43000137 | true | — | 6.84 (n=1) | 5486abc08d80 | [videos/can_give_g1_008.svg](videos/can_give_g1_008.svg) |
| can_give_g1 | 43000138 | true | — | 7.78 (n=1) | a5d94da0a42b | [videos/can_give_g1_009.svg](videos/can_give_g1_009.svg) |
| can_give_g1 | 43000140 | true | — | 6.84 (n=1) | 138c3425ad72 | [videos/can_give_g1_011.svg](videos/can_give_g1_011.svg) |
| can_give_g1 | 43000139 | true | — | 7.70 (n=1) | 611c1e4faa4a | [videos/can_give_g1_010.svg](videos/can_give_g1_010.svg) |
| can_give_g1 | 43000141 | true | — | 6.84 (n=1) | 4c225049f7cf | [videos/can_give_g1_012.svg](videos/can_give_g1_012.svg) |
| can_give_g1 | 43000143 | true | — | 6.82 (n=1) | 5aa3439ccc5e | [videos/can_give_g1_014.svg](videos/can_give_g1_014.svg) |
| can_give_g1 | 43000144 | true | — | 6.86 (n=1) | a1ab6946f373 | [videos/can_give_g1_015.svg](videos/can_give_g1_015.svg) |
| can_give_g1 | 43000142 | true | — | 7.76 (n=1) | 76d8047ef1a4 | [videos/can_give_g1_013.svg](videos/can_give_g1_013.svg) |
| can_give_g1 | 43000145 | true | — | 7.82 (n=1) | 428bf51a6e7b | [videos/can_give_g1_016.svg](videos/can_give_g1_016.svg) |
| can_give_g1 | 43000146 | true | — | 6.84 (n=1) | 818ce4c10e4e | [videos/can_give_g1_017.svg](videos/can_give_g1_017.svg) |
| can_give_g1 | 43000148 | true | — | 6.82 (n=1) | 6d89e00bfe59 | [videos/can_give_g1_019.svg](videos/can_give_g1_019.svg) |
| can_give_g1 | 43000147 | true | — | 7.70 (n=1) | 83c9992ff6a7 | [videos/can_give_g1_018.svg](videos/can_give_g1_018.svg) |
| can_give_g1 | 43000149 | true | — | 6.84 (n=1) | 4b72a3973c18 | [videos/can_give_g1_020.svg](videos/can_give_g1_020.svg) |
| can_give_g1 | 43000150 | true | — | 7.72 (n=1) | 3f0142cad8fc | [videos/can_give_g1_021.svg](videos/can_give_g1_021.svg) |
| can_give_g1 | 43000151 | true | — | 7.68 (n=1) | 4d954b51d100 | [videos/can_give_g1_022.svg](videos/can_give_g1_022.svg) |
| can_give_g1 | 43000152 | true | — | 7.78 (n=1) | 0f90ae448b82 | [videos/can_give_g1_023.svg](videos/can_give_g1_023.svg) |
| can_give_g1 | 43000153 | true | — | 7.76 (n=1) | 5350e3b86c85 | [videos/can_give_g1_024.svg](videos/can_give_g1_024.svg) |
| can_give_g1 | 43000154 | true | — | 6.82 (n=1) | 8e5974b44d8d | [videos/can_give_g1_025.svg](videos/can_give_g1_025.svg) |
| can_give_g1 | 43000155 | true | — | 6.82 (n=1) | d9dcbcf3d545 | [videos/can_give_g1_026.svg](videos/can_give_g1_026.svg) |
| can_give_g1 | 43000156 | true | — | 7.70 (n=1) | 4b49426e5601 | [videos/can_give_g1_027.svg](videos/can_give_g1_027.svg) |
| can_give_g1 | 43000158 | true | — | 7.72 (n=1) | 958126bb4a14 | [videos/can_give_g1_029.svg](videos/can_give_g1_029.svg) |
| can_give_g1 | 43000157 | true | — | 7.70 (n=1) | 1ba2694bb6c2 | [videos/can_give_g1_028.svg](videos/can_give_g1_028.svg) |
| can_give_g1 | 43000159 | true | — | 7.70 (n=1) | 7073e82b7bf8 | [videos/can_give_g1_030.svg](videos/can_give_g1_030.svg) |
| can_give_g1 | 43000160 | true | — | 6.82 (n=1) | 92b98f2d06a4 | [videos/can_give_g1_031.svg](videos/can_give_g1_031.svg) |
| can_give_g1 | 43000164 | true | — | 6.82 (n=1) | 7457f7143363 | [videos/can_give_g1_035.svg](videos/can_give_g1_035.svg) |
| can_give_g1 | 43000162 | true | — | 7.72 (n=1) | dd99f9ca0fd3 | [videos/can_give_g1_033.svg](videos/can_give_g1_033.svg) |
| can_give_g1 | 43000161 | true | — | 7.70 (n=1) | bfcf32865f40 | [videos/can_give_g1_032.svg](videos/can_give_g1_032.svg) |
| can_give_g1 | 43000163 | true | — | 7.72 (n=1) | 627365bda7f8 | [videos/can_give_g1_034.svg](videos/can_give_g1_034.svg) |
| can_give_g1 | 43000166 | true | — | 6.84 (n=1) | 8291a7ceaf70 | [videos/can_give_g1_037.svg](videos/can_give_g1_037.svg) |
| can_give_g1 | 43000168 | true | — | 6.82 (n=1) | 68d9f35964d5 | [videos/can_give_g1_039.svg](videos/can_give_g1_039.svg) |
| can_give_g1 | 43000165 | true | — | 7.76 (n=1) | e4c2c8c7ec3f | [videos/can_give_g1_036.svg](videos/can_give_g1_036.svg) |
| can_give_g1 | 43000167 | true | — | 7.72 (n=1) | 67a4b3e6e7c3 | [videos/can_give_g1_038.svg](videos/can_give_g1_038.svg) |
| can_give_g1 | 43000169 | true | — | 6.82 (n=1) | 659fa3799e5e | [videos/can_give_g1_040.svg](videos/can_give_g1_040.svg) |
| can_give_g1 | 43000170 | true | — | 6.82 (n=1) | 486b5c2cc70e | [videos/can_give_g1_041.svg](videos/can_give_g1_041.svg) |
| can_give_g1 | 43000171 | true | — | 6.82 (n=1) | 5a5d46f10d3c | [videos/can_give_g1_042.svg](videos/can_give_g1_042.svg) |
| can_give_g1 | 43000172 | true | — | 7.76 (n=1) | 699c33eb0d69 | [videos/can_give_g1_043.svg](videos/can_give_g1_043.svg) |
| can_give_g1 | 43000173 | true | — | 6.82 (n=1) | 21b6fa81b812 | [videos/can_give_g1_044.svg](videos/can_give_g1_044.svg) |
| can_give_g1 | 43000174 | true | — | 6.84 (n=1) | c0c20e2327a2 | [videos/can_give_g1_045.svg](videos/can_give_g1_045.svg) |
| can_give_g1 | 43000175 | true | — | 7.74 (n=1) | 499111a71bad | [videos/can_give_g1_046.svg](videos/can_give_g1_046.svg) |
| can_give_g1 | 43000176 | true | — | 6.82 (n=1) | 08157752e5f3 | [videos/can_give_g1_047.svg](videos/can_give_g1_047.svg) |
| can_give_g1 | 43000177 | true | — | 6.84 (n=1) | 1480ca4a5f19 | [videos/can_give_g1_048.svg](videos/can_give_g1_048.svg) |
| can_give_g1 | 43000178 | true | — | 7.70 (n=1) | 314bdcb3a270 | [videos/can_give_g1_049.svg](videos/can_give_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_give_heldout.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_give --adapter-arg task_spec=nist_arena/can_give_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=give -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_give_heldout-kinema-scripted_g1_can_handover_give-20261213-175638",
  "suite": {
    "name": "g1_can_give_heldout",
    "path": "suites/g1_can_give_heldout.yaml",
    "sha256": "8f6c57c7276948db959c37202d032643023e17cfa405da12bec9311f039cd3c5",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/can_give_g1/task.yaml",
    "task_spec_sha256": "69ebdf145e761fc01a3c7f2c4ff46118c065ee0e408d0473200a7e196cd229d3",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_give",
    "controller_checksum": "bbdba7895503219523c705203f9b110011a8fc2df7535784ca8462c678fad0d5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_give_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode give",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_give",
  "controller_checksum": "bbdba7895503219523c705203f9b110011a8fc2df7535784ca8462c678fad0d5",
  "physics": {
    "fixed_dt": 0.02,
    "solver_iterations": null,
    "enhanced_determinism": null
  },
  "seeds": {
    "base_seed": 43,
    "trials_per_task": 50,
    "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
    "per_task": {
      "can_give_g1": [
        43000129,
        43000130,
        43000131,
        43000132,
        43000133,
        43000134,
        43000135,
        43000136,
        43000137,
        43000138,
        43000139,
        43000140,
        43000141,
        43000142,
        43000143,
        43000144,
        43000145,
        43000146,
        43000147,
        43000148,
        43000149,
        43000150,
        43000151,
        43000152,
        43000153,
        43000154,
        43000155,
        43000156,
        43000157,
        43000158,
        43000159,
        43000160,
        43000161,
        43000162,
        43000163,
        43000164,
        43000165,
        43000166,
        43000167,
        43000168,
        43000169,
        43000170,
        43000171,
        43000172,
        43000173,
        43000174,
        43000175,
        43000176,
        43000177,
        43000178
      ]
    }
  },
  "git": {
    "commit": "0d7fe497c5a481deb200ab41c7f0204303cf92cb",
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
  "started_at": "2026-12-14T01:56:38+00:00",
  "ended_at": "2026-12-14T01:56:54+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_give_heldout.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_give",
    "--adapter-arg",
    "task_spec=nist_arena/can_give_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=give",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 16.399,
    "trials_per_s": 3.049
  }
}
```
</details>
