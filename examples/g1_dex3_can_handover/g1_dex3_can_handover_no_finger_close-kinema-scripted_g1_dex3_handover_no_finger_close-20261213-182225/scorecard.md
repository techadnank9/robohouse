# Humanoid benchmark — g1_dex3_can_handover_no_finger_close

Robot: g1 · Controller: scripted_g1_dex3_handover_no_finger_close · Suite: g1_dex3_can_handover_no_finger_close · Run: g1_dex3_can_handover_no_finger_close-kinema-scripted_g1_dex3_handover_no_finger_close-20261213-182225 · Date: 2026-12-14T02:22:25+00:00

50/50 reproduced exactly (n=50)

## Overall score

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_hand_g1_dex3 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 50 (n=50 trials) |


## Failure gallery

50 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_hand_g1_dex3 | 0.220 (p99 max 0.472) | 5.585 | 172 vs 50.0 required | 3.4× | n=50 |

Run throughput: 0.179 trials/s with 1 worker(s), 50 trials in 279.346 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_hand_g1_dex3 | 42000126 | false | timeout | 18.00 (n=1) | 20a98764fac1 | [videos/can_hand_g1_dex3_000.svg](videos/can_hand_g1_dex3_000.svg) |
| can_hand_g1_dex3 | 42000127 | false | timeout | 18.00 (n=1) | 6f6a468866a7 | [videos/can_hand_g1_dex3_001.svg](videos/can_hand_g1_dex3_001.svg) |
| can_hand_g1_dex3 | 42000128 | false | timeout | 18.00 (n=1) | dc7708680b60 | [videos/can_hand_g1_dex3_002.svg](videos/can_hand_g1_dex3_002.svg) |
| can_hand_g1_dex3 | 42000129 | false | timeout | 18.00 (n=1) | 764492819ba4 | [videos/can_hand_g1_dex3_003.svg](videos/can_hand_g1_dex3_003.svg) |
| can_hand_g1_dex3 | 42000130 | false | timeout | 18.00 (n=1) | 17a3d43214d2 | [videos/can_hand_g1_dex3_004.svg](videos/can_hand_g1_dex3_004.svg) |
| can_hand_g1_dex3 | 42000131 | false | timeout | 18.00 (n=1) | 3495e62bc0e4 | [videos/can_hand_g1_dex3_005.svg](videos/can_hand_g1_dex3_005.svg) |
| can_hand_g1_dex3 | 42000132 | false | timeout | 18.00 (n=1) | 973b4dd01fdd | [videos/can_hand_g1_dex3_006.svg](videos/can_hand_g1_dex3_006.svg) |
| can_hand_g1_dex3 | 42000133 | false | timeout | 18.00 (n=1) | 492ee1e7b118 | [videos/can_hand_g1_dex3_007.svg](videos/can_hand_g1_dex3_007.svg) |
| can_hand_g1_dex3 | 42000134 | false | timeout | 18.00 (n=1) | 2ebd25ac2c93 | [videos/can_hand_g1_dex3_008.svg](videos/can_hand_g1_dex3_008.svg) |
| can_hand_g1_dex3 | 42000135 | false | timeout | 18.00 (n=1) | 5ec4f78388d7 | [videos/can_hand_g1_dex3_009.svg](videos/can_hand_g1_dex3_009.svg) |
| can_hand_g1_dex3 | 42000136 | false | timeout | 18.00 (n=1) | d675e2359de5 | [videos/can_hand_g1_dex3_010.svg](videos/can_hand_g1_dex3_010.svg) |
| can_hand_g1_dex3 | 42000137 | false | timeout | 18.00 (n=1) | 0ed176e1b30c | [videos/can_hand_g1_dex3_011.svg](videos/can_hand_g1_dex3_011.svg) |
| can_hand_g1_dex3 | 42000138 | false | timeout | 18.00 (n=1) | 770fe746018c | [videos/can_hand_g1_dex3_012.svg](videos/can_hand_g1_dex3_012.svg) |
| can_hand_g1_dex3 | 42000139 | false | timeout | 18.00 (n=1) | 6e8cd5a77672 | [videos/can_hand_g1_dex3_013.svg](videos/can_hand_g1_dex3_013.svg) |
| can_hand_g1_dex3 | 42000140 | false | timeout | 18.00 (n=1) | 3e28adb9a78b | [videos/can_hand_g1_dex3_014.svg](videos/can_hand_g1_dex3_014.svg) |
| can_hand_g1_dex3 | 42000141 | false | timeout | 18.00 (n=1) | ec310596de53 | [videos/can_hand_g1_dex3_015.svg](videos/can_hand_g1_dex3_015.svg) |
| can_hand_g1_dex3 | 42000142 | false | timeout | 18.00 (n=1) | dec2feb13495 | [videos/can_hand_g1_dex3_016.svg](videos/can_hand_g1_dex3_016.svg) |
| can_hand_g1_dex3 | 42000143 | false | timeout | 18.00 (n=1) | f2c3abaae0d9 | [videos/can_hand_g1_dex3_017.svg](videos/can_hand_g1_dex3_017.svg) |
| can_hand_g1_dex3 | 42000144 | false | timeout | 18.00 (n=1) | 799c7f6cff90 | [videos/can_hand_g1_dex3_018.svg](videos/can_hand_g1_dex3_018.svg) |
| can_hand_g1_dex3 | 42000145 | false | timeout | 18.00 (n=1) | 0acd99df7471 | [videos/can_hand_g1_dex3_019.svg](videos/can_hand_g1_dex3_019.svg) |
| can_hand_g1_dex3 | 42000146 | false | timeout | 18.00 (n=1) | 6ab74618a33a | [videos/can_hand_g1_dex3_020.svg](videos/can_hand_g1_dex3_020.svg) |
| can_hand_g1_dex3 | 42000147 | false | timeout | 18.00 (n=1) | 0db24db1b707 | [videos/can_hand_g1_dex3_021.svg](videos/can_hand_g1_dex3_021.svg) |
| can_hand_g1_dex3 | 42000148 | false | timeout | 18.00 (n=1) | 57e1e48c8e1e | [videos/can_hand_g1_dex3_022.svg](videos/can_hand_g1_dex3_022.svg) |
| can_hand_g1_dex3 | 42000149 | false | timeout | 18.00 (n=1) | 387ab62fe1f2 | [videos/can_hand_g1_dex3_023.svg](videos/can_hand_g1_dex3_023.svg) |
| can_hand_g1_dex3 | 42000150 | false | timeout | 18.00 (n=1) | 060ce975eb1c | [videos/can_hand_g1_dex3_024.svg](videos/can_hand_g1_dex3_024.svg) |
| can_hand_g1_dex3 | 42000151 | false | timeout | 18.00 (n=1) | b04f1a5491ac | [videos/can_hand_g1_dex3_025.svg](videos/can_hand_g1_dex3_025.svg) |
| can_hand_g1_dex3 | 42000152 | false | timeout | 18.00 (n=1) | 4d1b53f5f9a6 | [videos/can_hand_g1_dex3_026.svg](videos/can_hand_g1_dex3_026.svg) |
| can_hand_g1_dex3 | 42000153 | false | timeout | 18.00 (n=1) | a6ab9bdc5b50 | [videos/can_hand_g1_dex3_027.svg](videos/can_hand_g1_dex3_027.svg) |
| can_hand_g1_dex3 | 42000154 | false | timeout | 18.00 (n=1) | 60cd98b6f7b6 | [videos/can_hand_g1_dex3_028.svg](videos/can_hand_g1_dex3_028.svg) |
| can_hand_g1_dex3 | 42000155 | false | timeout | 18.00 (n=1) | 1a2f47d93e6a | [videos/can_hand_g1_dex3_029.svg](videos/can_hand_g1_dex3_029.svg) |
| can_hand_g1_dex3 | 42000156 | false | timeout | 18.00 (n=1) | 760a0c8b7aab | [videos/can_hand_g1_dex3_030.svg](videos/can_hand_g1_dex3_030.svg) |
| can_hand_g1_dex3 | 42000157 | false | timeout | 18.00 (n=1) | c925e645e1a2 | [videos/can_hand_g1_dex3_031.svg](videos/can_hand_g1_dex3_031.svg) |
| can_hand_g1_dex3 | 42000158 | false | timeout | 18.00 (n=1) | 192bbcee84a1 | [videos/can_hand_g1_dex3_032.svg](videos/can_hand_g1_dex3_032.svg) |
| can_hand_g1_dex3 | 42000159 | false | timeout | 18.00 (n=1) | 95c3b52159ff | [videos/can_hand_g1_dex3_033.svg](videos/can_hand_g1_dex3_033.svg) |
| can_hand_g1_dex3 | 42000160 | false | timeout | 18.00 (n=1) | cb2252ecf1ab | [videos/can_hand_g1_dex3_034.svg](videos/can_hand_g1_dex3_034.svg) |
| can_hand_g1_dex3 | 42000161 | false | timeout | 18.00 (n=1) | be6408516732 | [videos/can_hand_g1_dex3_035.svg](videos/can_hand_g1_dex3_035.svg) |
| can_hand_g1_dex3 | 42000162 | false | timeout | 18.00 (n=1) | de3f6b287107 | [videos/can_hand_g1_dex3_036.svg](videos/can_hand_g1_dex3_036.svg) |
| can_hand_g1_dex3 | 42000163 | false | timeout | 18.00 (n=1) | b477546e2300 | [videos/can_hand_g1_dex3_037.svg](videos/can_hand_g1_dex3_037.svg) |
| can_hand_g1_dex3 | 42000164 | false | timeout | 18.00 (n=1) | 15519e6c3c92 | [videos/can_hand_g1_dex3_038.svg](videos/can_hand_g1_dex3_038.svg) |
| can_hand_g1_dex3 | 42000165 | false | timeout | 18.00 (n=1) | f7bc2e59ea9d | [videos/can_hand_g1_dex3_039.svg](videos/can_hand_g1_dex3_039.svg) |
| can_hand_g1_dex3 | 42000166 | false | timeout | 18.00 (n=1) | 2aaba986a4b0 | [videos/can_hand_g1_dex3_040.svg](videos/can_hand_g1_dex3_040.svg) |
| can_hand_g1_dex3 | 42000167 | false | timeout | 18.00 (n=1) | e576e8b2da07 | [videos/can_hand_g1_dex3_041.svg](videos/can_hand_g1_dex3_041.svg) |
| can_hand_g1_dex3 | 42000168 | false | timeout | 18.00 (n=1) | 60be60ab9b62 | [videos/can_hand_g1_dex3_042.svg](videos/can_hand_g1_dex3_042.svg) |
| can_hand_g1_dex3 | 42000169 | false | timeout | 18.00 (n=1) | dc41ca0d631c | [videos/can_hand_g1_dex3_043.svg](videos/can_hand_g1_dex3_043.svg) |
| can_hand_g1_dex3 | 42000170 | false | timeout | 18.00 (n=1) | 7fedd926f04f | [videos/can_hand_g1_dex3_044.svg](videos/can_hand_g1_dex3_044.svg) |
| can_hand_g1_dex3 | 42000171 | false | timeout | 18.00 (n=1) | e2debbd2ee16 | [videos/can_hand_g1_dex3_045.svg](videos/can_hand_g1_dex3_045.svg) |
| can_hand_g1_dex3 | 42000172 | false | timeout | 18.00 (n=1) | c4b72bc9bca3 | [videos/can_hand_g1_dex3_046.svg](videos/can_hand_g1_dex3_046.svg) |
| can_hand_g1_dex3 | 42000173 | false | timeout | 18.00 (n=1) | 6bf273a8ed3a | [videos/can_hand_g1_dex3_047.svg](videos/can_hand_g1_dex3_047.svg) |
| can_hand_g1_dex3 | 42000174 | false | timeout | 18.00 (n=1) | 946ce3c9a76e | [videos/can_hand_g1_dex3_048.svg](videos/can_hand_g1_dex3_048.svg) |
| can_hand_g1_dex3 | 42000175 | false | timeout | 18.00 (n=1) | 47583b1c7a75 | [videos/can_hand_g1_dex3_049.svg](videos/can_hand_g1_dex3_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_dex3_can_handover_no_finger_close.yaml --adapter kinema --workers 1 --adapter-arg timeout_s=600 --adapter-arg task_spec=nist_arena/can_hand_g1_dex3/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_dex3_handover --adapter-arg script_mode=no_finger_close --out examples/g1_dex3_can_handover
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_dex3_can_handover_no_finger_close-kinema-scripted_g1_dex3_handover_no_finger_close-20261213-182225",
  "suite": {
    "name": "g1_dex3_can_handover_no_finger_close",
    "path": "suites/g1_dex3_can_handover_no_finger_close.yaml",
    "sha256": "646ee150cee3ecab7d443cb45921a5e2f1c5b10b38b0550d1a6a2b9c52f43439",
    "n_tasks": 1,
    "trials_per_task": 50
  },
  "adapter": {
    "name": "kinema",
    "sim": "kinema",
    "sim_version": "3.16.0",
    "mujoco_version": "3.16.0",
    "backend": "mujoco_cpu",
    "task_spec_path": "~/Documents/robohouse-hbench/nist_arena/can_hand_g1_dex3/task.yaml",
    "task_spec_sha256": "b84ddd8be4887425e166a7bb0a32b3862cbcf20874e2e41f77971235fceef7c7",
    "policy_checkpoint_path": null,
    "policy_checkpoint_sha256": null,
    "controller": "scripted_g1_dex3_handover_no_finger_close",
    "controller_checksum": "e632362eb68bcd3b13961062c8896e8c628311e1b9003468a1df0ebe8770e063",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/Documents/robohouse-hbench/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/Documents/robohouse-hbench/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_hand_g1_dex3/task.yaml --run-dir '' --script g1_dex3_handover --script-mode no_finger_close",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 600.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_dex3_handover_no_finger_close",
  "controller_checksum": "e632362eb68bcd3b13961062c8896e8c628311e1b9003468a1df0ebe8770e063",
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
      "can_hand_g1_dex3": [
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
    "commit": "f4a6084070ec6de8ca4e982fc7ccd8e650cc8fbc",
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
  "started_at": "2026-12-14T02:22:25+00:00",
  "ended_at": "2026-12-14T02:27:04+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_dex3_can_handover_no_finger_close.yaml",
    "--adapter",
    "kinema",
    "--workers",
    "1",
    "--adapter-arg",
    "timeout_s=600",
    "--adapter-arg",
    "task_spec=nist_arena/can_hand_g1_dex3/task.yaml",
    "--adapter-arg",
    "run_dir=",
    "--adapter-arg",
    "script=g1_dex3_handover",
    "--adapter-arg",
    "script_mode=no_finger_close",
    "--out",
    "examples/g1_dex3_can_handover"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 1,
    "trials": 50,
    "wall_s": 279.346,
    "trials_per_s": 0.179
  }
}
```
</details>
