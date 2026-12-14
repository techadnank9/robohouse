# Humanoid benchmark — g1_cup_handover_no_raise

Robot: g1 · Controller: scripted_g1_can_handover_no_raise · Suite: g1_cup_handover_no_raise · Run: g1_cup_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-165642 · Date: 2026-12-14T00:56:42+00:00

50/50 reproduced exactly (n=50)

## Overall score

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| cup_handover_g1 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 50 (n=50 trials) |


## Failure gallery

50 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| cup_handover_g1 | 0.196 (p99 max 0.469) | 4.181 | 230 vs 50.0 required | 4.6× | n=50 |

Run throughput: 1.861 trials/s with 4 worker(s), 50 trials in 26.873 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| cup_handover_g1 | 42000127 | false | timeout | 8.00 (n=1) | 16734ddfc21f | [videos/cup_handover_g1_001.svg](videos/cup_handover_g1_001.svg) |
| cup_handover_g1 | 42000126 | false | timeout | 8.00 (n=1) | 951edfd1c301 | [videos/cup_handover_g1_000.svg](videos/cup_handover_g1_000.svg) |
| cup_handover_g1 | 42000129 | false | timeout | 8.00 (n=1) | 347cb879e20c | [videos/cup_handover_g1_003.svg](videos/cup_handover_g1_003.svg) |
| cup_handover_g1 | 42000128 | false | timeout | 8.00 (n=1) | 55ae4022654c | [videos/cup_handover_g1_002.svg](videos/cup_handover_g1_002.svg) |
| cup_handover_g1 | 42000130 | false | timeout | 8.00 (n=1) | c562d9b42771 | [videos/cup_handover_g1_004.svg](videos/cup_handover_g1_004.svg) |
| cup_handover_g1 | 42000132 | false | timeout | 8.00 (n=1) | 4de404ebf5c2 | [videos/cup_handover_g1_006.svg](videos/cup_handover_g1_006.svg) |
| cup_handover_g1 | 42000131 | false | timeout | 8.00 (n=1) | a017efaab442 | [videos/cup_handover_g1_005.svg](videos/cup_handover_g1_005.svg) |
| cup_handover_g1 | 42000133 | false | timeout | 8.00 (n=1) | 6b39dd411789 | [videos/cup_handover_g1_007.svg](videos/cup_handover_g1_007.svg) |
| cup_handover_g1 | 42000134 | false | timeout | 8.00 (n=1) | 0cd3ca484754 | [videos/cup_handover_g1_008.svg](videos/cup_handover_g1_008.svg) |
| cup_handover_g1 | 42000135 | false | timeout | 8.00 (n=1) | cbfff690f63f | [videos/cup_handover_g1_009.svg](videos/cup_handover_g1_009.svg) |
| cup_handover_g1 | 42000136 | false | timeout | 8.00 (n=1) | 9d76af1c0f0c | [videos/cup_handover_g1_010.svg](videos/cup_handover_g1_010.svg) |
| cup_handover_g1 | 42000137 | false | timeout | 8.00 (n=1) | f7c6a87febcb | [videos/cup_handover_g1_011.svg](videos/cup_handover_g1_011.svg) |
| cup_handover_g1 | 42000138 | false | timeout | 8.00 (n=1) | 5078f651822b | [videos/cup_handover_g1_012.svg](videos/cup_handover_g1_012.svg) |
| cup_handover_g1 | 42000139 | false | timeout | 8.00 (n=1) | 39895726af58 | [videos/cup_handover_g1_013.svg](videos/cup_handover_g1_013.svg) |
| cup_handover_g1 | 42000140 | false | timeout | 8.00 (n=1) | 9d69e59aa879 | [videos/cup_handover_g1_014.svg](videos/cup_handover_g1_014.svg) |
| cup_handover_g1 | 42000141 | false | timeout | 8.00 (n=1) | 8e4f7c463b93 | [videos/cup_handover_g1_015.svg](videos/cup_handover_g1_015.svg) |
| cup_handover_g1 | 42000142 | false | timeout | 8.00 (n=1) | e61468ab40f7 | [videos/cup_handover_g1_016.svg](videos/cup_handover_g1_016.svg) |
| cup_handover_g1 | 42000143 | false | timeout | 8.00 (n=1) | d8e974a70918 | [videos/cup_handover_g1_017.svg](videos/cup_handover_g1_017.svg) |
| cup_handover_g1 | 42000144 | false | timeout | 8.00 (n=1) | 8070f0be640c | [videos/cup_handover_g1_018.svg](videos/cup_handover_g1_018.svg) |
| cup_handover_g1 | 42000145 | false | timeout | 8.00 (n=1) | 7bccbd69b696 | [videos/cup_handover_g1_019.svg](videos/cup_handover_g1_019.svg) |
| cup_handover_g1 | 42000146 | false | timeout | 8.00 (n=1) | 0b8627c4a029 | [videos/cup_handover_g1_020.svg](videos/cup_handover_g1_020.svg) |
| cup_handover_g1 | 42000148 | false | timeout | 8.00 (n=1) | 7a1bf2858ea6 | [videos/cup_handover_g1_022.svg](videos/cup_handover_g1_022.svg) |
| cup_handover_g1 | 42000147 | false | timeout | 8.00 (n=1) | c42d36e11da5 | [videos/cup_handover_g1_021.svg](videos/cup_handover_g1_021.svg) |
| cup_handover_g1 | 42000149 | false | timeout | 8.00 (n=1) | f090253456b0 | [videos/cup_handover_g1_023.svg](videos/cup_handover_g1_023.svg) |
| cup_handover_g1 | 42000150 | false | timeout | 8.00 (n=1) | a477a1995871 | [videos/cup_handover_g1_024.svg](videos/cup_handover_g1_024.svg) |
| cup_handover_g1 | 42000151 | false | timeout | 8.00 (n=1) | 821a7ffba568 | [videos/cup_handover_g1_025.svg](videos/cup_handover_g1_025.svg) |
| cup_handover_g1 | 42000152 | false | timeout | 8.00 (n=1) | 312521da5fb2 | [videos/cup_handover_g1_026.svg](videos/cup_handover_g1_026.svg) |
| cup_handover_g1 | 42000153 | false | timeout | 8.00 (n=1) | 94551a62bd83 | [videos/cup_handover_g1_027.svg](videos/cup_handover_g1_027.svg) |
| cup_handover_g1 | 42000154 | false | timeout | 8.00 (n=1) | aa5e226cc702 | [videos/cup_handover_g1_028.svg](videos/cup_handover_g1_028.svg) |
| cup_handover_g1 | 42000155 | false | timeout | 8.00 (n=1) | c93e645dd7d6 | [videos/cup_handover_g1_029.svg](videos/cup_handover_g1_029.svg) |
| cup_handover_g1 | 42000156 | false | timeout | 8.00 (n=1) | 9b130f82c741 | [videos/cup_handover_g1_030.svg](videos/cup_handover_g1_030.svg) |
| cup_handover_g1 | 42000157 | false | timeout | 8.00 (n=1) | fb00b8015ae3 | [videos/cup_handover_g1_031.svg](videos/cup_handover_g1_031.svg) |
| cup_handover_g1 | 42000158 | false | timeout | 8.00 (n=1) | 73588abcc605 | [videos/cup_handover_g1_032.svg](videos/cup_handover_g1_032.svg) |
| cup_handover_g1 | 42000159 | false | timeout | 8.00 (n=1) | 0f08cecdbeb2 | [videos/cup_handover_g1_033.svg](videos/cup_handover_g1_033.svg) |
| cup_handover_g1 | 42000160 | false | timeout | 8.00 (n=1) | 94076bba2491 | [videos/cup_handover_g1_034.svg](videos/cup_handover_g1_034.svg) |
| cup_handover_g1 | 42000161 | false | timeout | 8.00 (n=1) | c7218ff045bb | [videos/cup_handover_g1_035.svg](videos/cup_handover_g1_035.svg) |
| cup_handover_g1 | 42000162 | false | timeout | 8.00 (n=1) | 2eae1ba0973e | [videos/cup_handover_g1_036.svg](videos/cup_handover_g1_036.svg) |
| cup_handover_g1 | 42000163 | false | timeout | 8.00 (n=1) | 1f77e8fd6f2b | [videos/cup_handover_g1_037.svg](videos/cup_handover_g1_037.svg) |
| cup_handover_g1 | 42000164 | false | timeout | 8.00 (n=1) | ec402cb4b80f | [videos/cup_handover_g1_038.svg](videos/cup_handover_g1_038.svg) |
| cup_handover_g1 | 42000165 | false | timeout | 8.00 (n=1) | a3496ec34c47 | [videos/cup_handover_g1_039.svg](videos/cup_handover_g1_039.svg) |
| cup_handover_g1 | 42000166 | false | timeout | 8.00 (n=1) | 467f264640f5 | [videos/cup_handover_g1_040.svg](videos/cup_handover_g1_040.svg) |
| cup_handover_g1 | 42000167 | false | timeout | 8.00 (n=1) | c432f4d14320 | [videos/cup_handover_g1_041.svg](videos/cup_handover_g1_041.svg) |
| cup_handover_g1 | 42000168 | false | timeout | 8.00 (n=1) | 51451ce29179 | [videos/cup_handover_g1_042.svg](videos/cup_handover_g1_042.svg) |
| cup_handover_g1 | 42000169 | false | timeout | 8.00 (n=1) | 17697b47e934 | [videos/cup_handover_g1_043.svg](videos/cup_handover_g1_043.svg) |
| cup_handover_g1 | 42000170 | false | timeout | 8.00 (n=1) | 4e71641a55f6 | [videos/cup_handover_g1_044.svg](videos/cup_handover_g1_044.svg) |
| cup_handover_g1 | 42000171 | false | timeout | 8.00 (n=1) | 9512033b02e4 | [videos/cup_handover_g1_045.svg](videos/cup_handover_g1_045.svg) |
| cup_handover_g1 | 42000172 | false | timeout | 8.00 (n=1) | e310f3181de2 | [videos/cup_handover_g1_046.svg](videos/cup_handover_g1_046.svg) |
| cup_handover_g1 | 42000173 | false | timeout | 8.00 (n=1) | db8a4263189f | [videos/cup_handover_g1_047.svg](videos/cup_handover_g1_047.svg) |
| cup_handover_g1 | 42000174 | false | timeout | 8.00 (n=1) | 1d009071a1fe | [videos/cup_handover_g1_048.svg](videos/cup_handover_g1_048.svg) |
| cup_handover_g1 | 42000175 | false | timeout | 8.00 (n=1) | a32147809031 | [videos/cup_handover_g1_049.svg](videos/cup_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_cup_handover_no_raise.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_cup2 --adapter-arg task_spec=nist_arena/cup_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=no_raise -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_cup_handover_no_raise-kinema-scripted_g1_can_handover_no_raise-20261213-165642",
  "suite": {
    "name": "g1_cup_handover_no_raise",
    "path": "suites/g1_cup_handover_no_raise.yaml",
    "sha256": "7f0c6a26cfe364fae08b2551c99d58bdacaf94caa650221be8bc8e4ba54c32aa",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/workspace/robohouse-push/nist_arena/cup_handover_g1/task.yaml",
    "task_spec_sha256": "425f1699c8a7837b55f722567be1e9fa63f8f7f661f6114944fdc18747ba1c15",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_can_handover_no_raise",
    "controller_checksum": "b6954564178302830287337276c80ef2b4e267dcf735891b26ba1080a7ed7f67",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/cup_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode no_raise",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_no_raise",
  "controller_checksum": "b6954564178302830287337276c80ef2b4e267dcf735891b26ba1080a7ed7f67",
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
      "cup_handover_g1": [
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
    "commit": "6511d111e88457c85650929923cd4fdae1409b88",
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
  "started_at": "2026-12-14T00:56:42+00:00",
  "ended_at": "2026-12-14T00:57:09+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_cup_handover_no_raise.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "4",
    "--out",
    "/private/tmp/claude-501/s/710040545391/scratchpad/hb_cup2",
    "--adapter-arg",
    "task_spec=nist_arena/cup_handover_g1/task.yaml",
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
    "wall_s": 26.873,
    "trials_per_s": 1.861
  }
}
```
</details>
