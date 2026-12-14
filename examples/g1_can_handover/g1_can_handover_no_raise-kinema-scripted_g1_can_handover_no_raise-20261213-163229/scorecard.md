# Humanoid benchmark — g1_can_handover_no_raise

Robot: g1 · Controller: scripted_g1_can_handover_no_raise · Suite: g1_can_handover_no_raise · Run: g1_can_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-163229 · Date: 2026-12-14T00:32:29+00:00

50/50 reproduced exactly (n=50)

## Overall score

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_handover_g1 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 50 (n=50 trials) |


## Failure gallery

50 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_handover_g1 | 0.173 (p99 max 0.391) | 3.783 | 254 vs 50.0 required | 5.1× | n=50 |

Run throughput: 2.035 trials/s with 4 worker(s), 50 trials in 24.575 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_handover_g1 | 42000127 | false | timeout | 8.00 (n=1) | b4757de39c01 | [videos/can_handover_g1_001.svg](videos/can_handover_g1_001.svg) |
| can_handover_g1 | 42000129 | false | timeout | 8.00 (n=1) | bc86bff3cee4 | [videos/can_handover_g1_003.svg](videos/can_handover_g1_003.svg) |
| can_handover_g1 | 42000128 | false | timeout | 8.00 (n=1) | 2bdf82c4a7a0 | [videos/can_handover_g1_002.svg](videos/can_handover_g1_002.svg) |
| can_handover_g1 | 42000126 | false | timeout | 8.00 (n=1) | 0f276679b315 | [videos/can_handover_g1_000.svg](videos/can_handover_g1_000.svg) |
| can_handover_g1 | 42000130 | false | timeout | 8.00 (n=1) | 49ba34c7de0b | [videos/can_handover_g1_004.svg](videos/can_handover_g1_004.svg) |
| can_handover_g1 | 42000131 | false | timeout | 8.00 (n=1) | c648584c952f | [videos/can_handover_g1_005.svg](videos/can_handover_g1_005.svg) |
| can_handover_g1 | 42000133 | false | timeout | 8.00 (n=1) | f67e4fa30934 | [videos/can_handover_g1_007.svg](videos/can_handover_g1_007.svg) |
| can_handover_g1 | 42000132 | false | timeout | 8.00 (n=1) | c0ab8b3392fd | [videos/can_handover_g1_006.svg](videos/can_handover_g1_006.svg) |
| can_handover_g1 | 42000134 | false | timeout | 8.00 (n=1) | daec962f69c4 | [videos/can_handover_g1_008.svg](videos/can_handover_g1_008.svg) |
| can_handover_g1 | 42000136 | false | timeout | 8.00 (n=1) | 22e920a6d521 | [videos/can_handover_g1_010.svg](videos/can_handover_g1_010.svg) |
| can_handover_g1 | 42000135 | false | timeout | 8.00 (n=1) | e542b77255c9 | [videos/can_handover_g1_009.svg](videos/can_handover_g1_009.svg) |
| can_handover_g1 | 42000137 | false | timeout | 8.00 (n=1) | 0820d15649b3 | [videos/can_handover_g1_011.svg](videos/can_handover_g1_011.svg) |
| can_handover_g1 | 42000138 | false | timeout | 8.00 (n=1) | b1d88158fa07 | [videos/can_handover_g1_012.svg](videos/can_handover_g1_012.svg) |
| can_handover_g1 | 42000139 | false | timeout | 8.00 (n=1) | 47710d8b13b8 | [videos/can_handover_g1_013.svg](videos/can_handover_g1_013.svg) |
| can_handover_g1 | 42000141 | false | timeout | 8.00 (n=1) | 52d89c10470c | [videos/can_handover_g1_015.svg](videos/can_handover_g1_015.svg) |
| can_handover_g1 | 42000140 | false | timeout | 8.00 (n=1) | c5c69942824f | [videos/can_handover_g1_014.svg](videos/can_handover_g1_014.svg) |
| can_handover_g1 | 42000142 | false | timeout | 8.00 (n=1) | 2625d9c58861 | [videos/can_handover_g1_016.svg](videos/can_handover_g1_016.svg) |
| can_handover_g1 | 42000143 | false | timeout | 8.00 (n=1) | 62e1a0e6ace0 | [videos/can_handover_g1_017.svg](videos/can_handover_g1_017.svg) |
| can_handover_g1 | 42000144 | false | timeout | 8.00 (n=1) | f86aef1e65dd | [videos/can_handover_g1_018.svg](videos/can_handover_g1_018.svg) |
| can_handover_g1 | 42000145 | false | timeout | 8.00 (n=1) | 43e3d154efda | [videos/can_handover_g1_019.svg](videos/can_handover_g1_019.svg) |
| can_handover_g1 | 42000147 | false | timeout | 8.00 (n=1) | 6c7947ca6df8 | [videos/can_handover_g1_021.svg](videos/can_handover_g1_021.svg) |
| can_handover_g1 | 42000146 | false | timeout | 8.00 (n=1) | 11e138f06334 | [videos/can_handover_g1_020.svg](videos/can_handover_g1_020.svg) |
| can_handover_g1 | 42000148 | false | timeout | 8.00 (n=1) | ee4f695ec700 | [videos/can_handover_g1_022.svg](videos/can_handover_g1_022.svg) |
| can_handover_g1 | 42000149 | false | timeout | 8.00 (n=1) | 9af3a1f2ae0c | [videos/can_handover_g1_023.svg](videos/can_handover_g1_023.svg) |
| can_handover_g1 | 42000150 | false | timeout | 8.00 (n=1) | fd47a991b9a8 | [videos/can_handover_g1_024.svg](videos/can_handover_g1_024.svg) |
| can_handover_g1 | 42000151 | false | timeout | 8.00 (n=1) | 7997718b1e2f | [videos/can_handover_g1_025.svg](videos/can_handover_g1_025.svg) |
| can_handover_g1 | 42000152 | false | timeout | 8.00 (n=1) | 2df800319ca1 | [videos/can_handover_g1_026.svg](videos/can_handover_g1_026.svg) |
| can_handover_g1 | 42000153 | false | timeout | 8.00 (n=1) | 274f683bccec | [videos/can_handover_g1_027.svg](videos/can_handover_g1_027.svg) |
| can_handover_g1 | 42000154 | false | timeout | 8.00 (n=1) | bebc86017433 | [videos/can_handover_g1_028.svg](videos/can_handover_g1_028.svg) |
| can_handover_g1 | 42000155 | false | timeout | 8.00 (n=1) | 7bc70c2e158c | [videos/can_handover_g1_029.svg](videos/can_handover_g1_029.svg) |
| can_handover_g1 | 42000156 | false | timeout | 8.00 (n=1) | 24ec2a22967c | [videos/can_handover_g1_030.svg](videos/can_handover_g1_030.svg) |
| can_handover_g1 | 42000157 | false | timeout | 8.00 (n=1) | a18292572356 | [videos/can_handover_g1_031.svg](videos/can_handover_g1_031.svg) |
| can_handover_g1 | 42000158 | false | timeout | 8.00 (n=1) | 68c7b8fc05af | [videos/can_handover_g1_032.svg](videos/can_handover_g1_032.svg) |
| can_handover_g1 | 42000159 | false | timeout | 8.00 (n=1) | 9ab9435d70c7 | [videos/can_handover_g1_033.svg](videos/can_handover_g1_033.svg) |
| can_handover_g1 | 42000160 | false | timeout | 8.00 (n=1) | 79d7a46b2a24 | [videos/can_handover_g1_034.svg](videos/can_handover_g1_034.svg) |
| can_handover_g1 | 42000161 | false | timeout | 8.00 (n=1) | 6495b6c98cf2 | [videos/can_handover_g1_035.svg](videos/can_handover_g1_035.svg) |
| can_handover_g1 | 42000162 | false | timeout | 8.00 (n=1) | bdf4d64e8f82 | [videos/can_handover_g1_036.svg](videos/can_handover_g1_036.svg) |
| can_handover_g1 | 42000163 | false | timeout | 8.00 (n=1) | 52d7f1bad75a | [videos/can_handover_g1_037.svg](videos/can_handover_g1_037.svg) |
| can_handover_g1 | 42000164 | false | timeout | 8.00 (n=1) | 02800f803593 | [videos/can_handover_g1_038.svg](videos/can_handover_g1_038.svg) |
| can_handover_g1 | 42000165 | false | timeout | 8.00 (n=1) | f4aed1f7ce3b | [videos/can_handover_g1_039.svg](videos/can_handover_g1_039.svg) |
| can_handover_g1 | 42000166 | false | timeout | 8.00 (n=1) | ac1474989a48 | [videos/can_handover_g1_040.svg](videos/can_handover_g1_040.svg) |
| can_handover_g1 | 42000167 | false | timeout | 8.00 (n=1) | 4f30f207fe02 | [videos/can_handover_g1_041.svg](videos/can_handover_g1_041.svg) |
| can_handover_g1 | 42000168 | false | timeout | 8.00 (n=1) | a1e81ab14bb0 | [videos/can_handover_g1_042.svg](videos/can_handover_g1_042.svg) |
| can_handover_g1 | 42000169 | false | timeout | 8.00 (n=1) | 4bd5fd2d8dbf | [videos/can_handover_g1_043.svg](videos/can_handover_g1_043.svg) |
| can_handover_g1 | 42000170 | false | timeout | 8.00 (n=1) | 73f3a370652e | [videos/can_handover_g1_044.svg](videos/can_handover_g1_044.svg) |
| can_handover_g1 | 42000171 | false | timeout | 8.00 (n=1) | 419bc6c88b40 | [videos/can_handover_g1_045.svg](videos/can_handover_g1_045.svg) |
| can_handover_g1 | 42000172 | false | timeout | 8.00 (n=1) | b8f4bba5f320 | [videos/can_handover_g1_046.svg](videos/can_handover_g1_046.svg) |
| can_handover_g1 | 42000173 | false | timeout | 8.00 (n=1) | 2fb55abb754a | [videos/can_handover_g1_047.svg](videos/can_handover_g1_047.svg) |
| can_handover_g1 | 42000174 | false | timeout | 8.00 (n=1) | 1740ccd989fc | [videos/can_handover_g1_048.svg](videos/can_handover_g1_048.svg) |
| can_handover_g1 | 42000175 | false | timeout | 8.00 (n=1) | 510a1919a5bc | [videos/can_handover_g1_049.svg](videos/can_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_handover_no_raise.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_can --adapter-arg task_spec=nist_arena/can_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=no_raise -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-163229",
  "suite": {
    "name": "g1_can_handover_no_raise",
    "path": "suites/g1_can_handover_no_raise.yaml",
    "sha256": "4c3c21b865c9c9a2050c68e4f7e39b0d94bdddafed044e8ff8d30b8d13950175",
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
    "controller": "scripted_g1_can_handover_no_raise",
    "controller_checksum": "cd8a663f1525311217fa197a204843d889e76b3dd79098c183f5758a181cffb5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode no_raise",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_no_raise",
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
  "started_at": "2026-12-14T00:32:29+00:00",
  "ended_at": "2026-12-14T00:32:53+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_handover_no_raise.yaml",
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
    "script_mode=no_raise",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 24.575,
    "trials_per_s": 2.035
  }
}
```
</details>
