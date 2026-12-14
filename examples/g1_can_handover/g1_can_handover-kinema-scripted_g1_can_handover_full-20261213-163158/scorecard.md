# Humanoid benchmark — g1_can_handover

Robot: g1 · Controller: scripted_g1_can_handover_full · Suite: g1_can_handover · Run: g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158 · Date: 2026-12-14T00:31:58+00:00

50/50 reproduced exactly (n=50)

## Overall score

92.0% [mean Wilson bounds 81.2%, 96.8%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

92.0% [mean Wilson bounds 81.2%, 96.8%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_handover_g1 | n=50 | 92.0% [81.2%, 96.8%] (n=50) | 2.90 (2.84–3.06; n=46) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 4 (n=50 trials) |


## Failure gallery

4 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_handover_g1 | 0.168 (p99 max 0.458) | 3.616 | 265 vs 50.0 required | 5.3× | n=50 |

Run throughput: 3.896 trials/s with 4 worker(s), 50 trials in 12.833 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_handover_g1 | 42000126 | true | — | 2.64 (n=1) | bfd3c5c5adfd | [videos/can_handover_g1_000.svg](videos/can_handover_g1_000.svg) |
| can_handover_g1 | 42000127 | true | — | 2.88 (n=1) | 51f6add8376c | [videos/can_handover_g1_001.svg](videos/can_handover_g1_001.svg) |
| can_handover_g1 | 42000128 | true | — | 2.84 (n=1) | 385e3230ab1e | [videos/can_handover_g1_002.svg](videos/can_handover_g1_002.svg) |
| can_handover_g1 | 42000129 | true | — | 3.06 (n=1) | 484b357e53db | [videos/can_handover_g1_003.svg](videos/can_handover_g1_003.svg) |
| can_handover_g1 | 42000130 | true | — | 2.88 (n=1) | 073b7f4d011a | [videos/can_handover_g1_004.svg](videos/can_handover_g1_004.svg) |
| can_handover_g1 | 42000131 | true | — | 2.90 (n=1) | 880a572f912c | [videos/can_handover_g1_005.svg](videos/can_handover_g1_005.svg) |
| can_handover_g1 | 42000132 | true | — | 2.92 (n=1) | e4e28b152757 | [videos/can_handover_g1_006.svg](videos/can_handover_g1_006.svg) |
| can_handover_g1 | 42000133 | true | — | 2.88 (n=1) | 92dbd9044411 | [videos/can_handover_g1_007.svg](videos/can_handover_g1_007.svg) |
| can_handover_g1 | 42000135 | true | — | 2.84 (n=1) | 93d8178c04f5 | [videos/can_handover_g1_009.svg](videos/can_handover_g1_009.svg) |
| can_handover_g1 | 42000136 | true | — | 2.78 (n=1) | ad174c7712cf | [videos/can_handover_g1_010.svg](videos/can_handover_g1_010.svg) |
| can_handover_g1 | 42000137 | true | — | 2.78 (n=1) | 9fdb0cc549ab | [videos/can_handover_g1_011.svg](videos/can_handover_g1_011.svg) |
| can_handover_g1 | 42000139 | true | — | 2.86 (n=1) | bf9da8695761 | [videos/can_handover_g1_013.svg](videos/can_handover_g1_013.svg) |
| can_handover_g1 | 42000140 | true | — | 2.90 (n=1) | f186628584fb | [videos/can_handover_g1_014.svg](videos/can_handover_g1_014.svg) |
| can_handover_g1 | 42000134 | false | timeout | 8.00 (n=1) | 2ff1066b069e | [videos/can_handover_g1_008.svg](videos/can_handover_g1_008.svg) |
| can_handover_g1 | 42000138 | true | — | 5.48 (n=1) | ec4a567ab942 | [videos/can_handover_g1_012.svg](videos/can_handover_g1_012.svg) |
| can_handover_g1 | 42000142 | true | — | 2.86 (n=1) | e4115604a8dd | [videos/can_handover_g1_016.svg](videos/can_handover_g1_016.svg) |
| can_handover_g1 | 42000143 | true | — | 2.60 (n=1) | 1cbe9b04fd4b | [videos/can_handover_g1_017.svg](videos/can_handover_g1_017.svg) |
| can_handover_g1 | 42000144 | true | — | 2.90 (n=1) | 4e2e151ec301 | [videos/can_handover_g1_018.svg](videos/can_handover_g1_018.svg) |
| can_handover_g1 | 42000141 | true | — | 5.44 (n=1) | cd41afb1cd76 | [videos/can_handover_g1_015.svg](videos/can_handover_g1_015.svg) |
| can_handover_g1 | 42000145 | true | — | 2.88 (n=1) | 3d6ca8a87f77 | [videos/can_handover_g1_019.svg](videos/can_handover_g1_019.svg) |
| can_handover_g1 | 42000146 | true | — | 2.86 (n=1) | 107762d69a36 | [videos/can_handover_g1_020.svg](videos/can_handover_g1_020.svg) |
| can_handover_g1 | 42000147 | true | — | 3.06 (n=1) | 244b3c231b33 | [videos/can_handover_g1_021.svg](videos/can_handover_g1_021.svg) |
| can_handover_g1 | 42000149 | true | — | 2.86 (n=1) | 9fb5507ba2e8 | [videos/can_handover_g1_023.svg](videos/can_handover_g1_023.svg) |
| can_handover_g1 | 42000150 | true | — | 2.68 (n=1) | c79d6352d825 | [videos/can_handover_g1_024.svg](videos/can_handover_g1_024.svg) |
| can_handover_g1 | 42000151 | true | — | 2.90 (n=1) | fbd3c8c452c4 | [videos/can_handover_g1_025.svg](videos/can_handover_g1_025.svg) |
| can_handover_g1 | 42000152 | true | — | 3.08 (n=1) | 36e7f4b50dd2 | [videos/can_handover_g1_026.svg](videos/can_handover_g1_026.svg) |
| can_handover_g1 | 42000153 | true | — | 3.12 (n=1) | 6641cf0f9645 | [videos/can_handover_g1_027.svg](videos/can_handover_g1_027.svg) |
| can_handover_g1 | 42000148 | false | timeout | 8.00 (n=1) | 90bbaf58280f | [videos/can_handover_g1_022.svg](videos/can_handover_g1_022.svg) |
| can_handover_g1 | 42000154 | true | — | 2.78 (n=1) | db70b56607fb | [videos/can_handover_g1_028.svg](videos/can_handover_g1_028.svg) |
| can_handover_g1 | 42000155 | true | — | 3.10 (n=1) | b96ed2199529 | [videos/can_handover_g1_029.svg](videos/can_handover_g1_029.svg) |
| can_handover_g1 | 42000156 | true | — | 2.90 (n=1) | 028772c406cf | [videos/can_handover_g1_030.svg](videos/can_handover_g1_030.svg) |
| can_handover_g1 | 42000157 | true | — | 3.14 (n=1) | f2f7e7386257 | [videos/can_handover_g1_031.svg](videos/can_handover_g1_031.svg) |
| can_handover_g1 | 42000158 | true | — | 2.90 (n=1) | 8d9638a3c5b5 | [videos/can_handover_g1_032.svg](videos/can_handover_g1_032.svg) |
| can_handover_g1 | 42000159 | true | — | 2.92 (n=1) | 75d9afd7bd93 | [videos/can_handover_g1_033.svg](videos/can_handover_g1_033.svg) |
| can_handover_g1 | 42000161 | true | — | 2.90 (n=1) | 9e36462b3027 | [videos/can_handover_g1_035.svg](videos/can_handover_g1_035.svg) |
| can_handover_g1 | 42000160 | true | — | 4.44 (n=1) | b223d5f3fa40 | [videos/can_handover_g1_034.svg](videos/can_handover_g1_034.svg) |
| can_handover_g1 | 42000163 | true | — | 3.06 (n=1) | 5f4cdaf1141a | [videos/can_handover_g1_037.svg](videos/can_handover_g1_037.svg) |
| can_handover_g1 | 42000162 | true | — | 4.12 (n=1) | a8e64df26fe8 | [videos/can_handover_g1_036.svg](videos/can_handover_g1_036.svg) |
| can_handover_g1 | 42000165 | true | — | 2.90 (n=1) | e6d03ff7f3ab | [videos/can_handover_g1_039.svg](videos/can_handover_g1_039.svg) |
| can_handover_g1 | 42000167 | true | — | 2.82 (n=1) | c5dbf86b8229 | [videos/can_handover_g1_041.svg](videos/can_handover_g1_041.svg) |
| can_handover_g1 | 42000168 | true | — | 2.64 (n=1) | 6a4ec1cec894 | [videos/can_handover_g1_042.svg](videos/can_handover_g1_042.svg) |
| can_handover_g1 | 42000164 | false | timeout | 8.00 (n=1) | ab9f86fc8234 | [videos/can_handover_g1_038.svg](videos/can_handover_g1_038.svg) |
| can_handover_g1 | 42000169 | true | — | 2.60 (n=1) | 0a079b1178f6 | [videos/can_handover_g1_043.svg](videos/can_handover_g1_043.svg) |
| can_handover_g1 | 42000166 | false | timeout | 8.00 (n=1) | da5100dae79c | [videos/can_handover_g1_040.svg](videos/can_handover_g1_040.svg) |
| can_handover_g1 | 42000171 | true | — | 2.88 (n=1) | 37390aac74ee | [videos/can_handover_g1_045.svg](videos/can_handover_g1_045.svg) |
| can_handover_g1 | 42000172 | true | — | 3.86 (n=1) | fbb7bf6e7466 | [videos/can_handover_g1_046.svg](videos/can_handover_g1_046.svg) |
| can_handover_g1 | 42000170 | true | — | 5.50 (n=1) | d336044d8bfb | [videos/can_handover_g1_044.svg](videos/can_handover_g1_044.svg) |
| can_handover_g1 | 42000173 | true | — | 3.06 (n=1) | f5a7f5288af5 | [videos/can_handover_g1_047.svg](videos/can_handover_g1_047.svg) |
| can_handover_g1 | 42000174 | true | — | 3.04 (n=1) | 2b05076c7412 | [videos/can_handover_g1_048.svg](videos/can_handover_g1_048.svg) |
| can_handover_g1 | 42000175 | true | — | 2.84 (n=1) | 2ac501c67800 | [videos/can_handover_g1_049.svg](videos/can_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_handover.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_can --adapter-arg task_spec=nist_arena/can_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=full -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_handover-kinema-scripted_g1_can_handover_full-20261213-163158",
  "suite": {
    "name": "g1_can_handover",
    "path": "suites/g1_can_handover.yaml",
    "sha256": "84b7910674bdff30fcfab34c417f82d4c38b4ab546d994bf7028831d25860860",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/can_handover_g1/task.yaml",
    "task_spec_sha256": "cd34e6262d4381652a84919870d03d2708931c499bd81751b89755a39a934e13",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_full",
    "controller_checksum": "cd8a663f1525311217fa197a204843d889e76b3dd79098c183f5758a181cffb5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode full",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_full",
  "controller_checksum": "cd8a663f1525311217fa197a204843d889e76b3dd79098c183f5758a181cffb5",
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
      "can_handover_g1": [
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
    "commit": "88421511454e228073af6a7cc3dbe62599c27d2a",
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
  "started_at": "2026-12-14T00:31:58+00:00",
  "ended_at": "2026-12-14T00:32:11+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_handover.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_can",
    "--adapter-arg",
    "task_spec=nist_arena/can_handover_g1/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_can_handover",
    "--adapter-arg",
    "script_mode=full",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 12.833,
    "trials_per_s": 3.896
  }
}
```
</details>
