# Humanoid benchmark — g1_can_handover_firm_squeeze

Robot: g1 · Controller: scripted_g1_can_handover_firm_squeeze · Suite: g1_can_handover_firm_squeeze · Run: g1_can_handover_firm_squeeze-kinema-scripted_g1_can_handover_firm_squeeze-20261213-163213 · Date: 2026-12-14T00:32:13+00:00

50/50 reproduced exactly (n=50)

## Overall score

84.0% [mean Wilson bounds 71.5%, 91.7%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

84.0% [mean Wilson bounds 71.5%, 91.7%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_handover_g1 | n=50 | 84.0% [71.5%, 91.7%] (n=50) | 2.62 (2.62–2.64; n=42) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 8 (n=50 trials) |


## Failure gallery

8 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_handover_g1 | 0.174 (p99 max 0.422) | 3.945 | 244 vs 50.0 required | 4.9× | n=50 |

Run throughput: 3.772 trials/s with 4 worker(s), 50 trials in 13.254 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_handover_g1 | 42000128 | true | — | 2.64 (n=1) | 2177ed3b9c03 | [videos/can_handover_g1_002.svg](videos/can_handover_g1_002.svg) |
| can_handover_g1 | 42000127 | true | — | 2.66 (n=1) | 9f3a95aa0478 | [videos/can_handover_g1_001.svg](videos/can_handover_g1_001.svg) |
| can_handover_g1 | 42000129 | true | — | 2.62 (n=1) | 1c0f1d07aa83 | [videos/can_handover_g1_003.svg](videos/can_handover_g1_003.svg) |
| can_handover_g1 | 42000130 | true | — | 2.68 (n=1) | 0b567c5c488c | [videos/can_handover_g1_004.svg](videos/can_handover_g1_004.svg) |
| can_handover_g1 | 42000131 | true | — | 2.64 (n=1) | 869379477407 | [videos/can_handover_g1_005.svg](videos/can_handover_g1_005.svg) |
| can_handover_g1 | 42000132 | true | — | 2.66 (n=1) | a59acdd40588 | [videos/can_handover_g1_006.svg](videos/can_handover_g1_006.svg) |
| can_handover_g1 | 42000126 | false | timeout | 8.00 (n=1) | d518fb4f5a35 | [videos/can_handover_g1_000.svg](videos/can_handover_g1_000.svg) |
| can_handover_g1 | 42000133 | true | — | 2.62 (n=1) | 12a627bc8f66 | [videos/can_handover_g1_007.svg](videos/can_handover_g1_007.svg) |
| can_handover_g1 | 42000134 | true | — | 2.64 (n=1) | 359e016e4780 | [videos/can_handover_g1_008.svg](videos/can_handover_g1_008.svg) |
| can_handover_g1 | 42000135 | true | — | 2.60 (n=1) | 07e7c52eb991 | [videos/can_handover_g1_009.svg](videos/can_handover_g1_009.svg) |
| can_handover_g1 | 42000136 | true | — | 2.68 (n=1) | 90e0e6e9a06b | [videos/can_handover_g1_010.svg](videos/can_handover_g1_010.svg) |
| can_handover_g1 | 42000138 | true | — | 2.56 (n=1) | 7689ed7d4a18 | [videos/can_handover_g1_012.svg](videos/can_handover_g1_012.svg) |
| can_handover_g1 | 42000139 | true | — | 2.60 (n=1) | 17b8fd2183f3 | [videos/can_handover_g1_013.svg](videos/can_handover_g1_013.svg) |
| can_handover_g1 | 42000140 | true | — | 2.62 (n=1) | 699b39456d78 | [videos/can_handover_g1_014.svg](videos/can_handover_g1_014.svg) |
| can_handover_g1 | 42000142 | true | — | 2.62 (n=1) | 98e3dcfd819b | [videos/can_handover_g1_016.svg](videos/can_handover_g1_016.svg) |
| can_handover_g1 | 42000141 | true | — | 2.66 (n=1) | 70ab5af1b777 | [videos/can_handover_g1_015.svg](videos/can_handover_g1_015.svg) |
| can_handover_g1 | 42000137 | false | timeout | 8.00 (n=1) | ba7952344130 | [videos/can_handover_g1_011.svg](videos/can_handover_g1_011.svg) |
| can_handover_g1 | 42000144 | true | — | 2.64 (n=1) | 5078386e1b43 | [videos/can_handover_g1_018.svg](videos/can_handover_g1_018.svg) |
| can_handover_g1 | 42000145 | true | — | 2.62 (n=1) | 36659be8d204 | [videos/can_handover_g1_019.svg](videos/can_handover_g1_019.svg) |
| can_handover_g1 | 42000146 | true | — | 2.62 (n=1) | 884cf660b17f | [videos/can_handover_g1_020.svg](videos/can_handover_g1_020.svg) |
| can_handover_g1 | 42000147 | true | — | 2.62 (n=1) | 02125dfc17ee | [videos/can_handover_g1_021.svg](videos/can_handover_g1_021.svg) |
| can_handover_g1 | 42000148 | true | — | 2.62 (n=1) | fd73bb94184b | [videos/can_handover_g1_022.svg](videos/can_handover_g1_022.svg) |
| can_handover_g1 | 42000143 | false | timeout | 8.00 (n=1) | d6913473fad5 | [videos/can_handover_g1_017.svg](videos/can_handover_g1_017.svg) |
| can_handover_g1 | 42000149 | true | — | 2.62 (n=1) | 94b958655ce1 | [videos/can_handover_g1_023.svg](videos/can_handover_g1_023.svg) |
| can_handover_g1 | 42000151 | true | — | 2.68 (n=1) | b2c7af83ed65 | [videos/can_handover_g1_025.svg](videos/can_handover_g1_025.svg) |
| can_handover_g1 | 42000152 | true | — | 2.62 (n=1) | 504bbbd2785b | [videos/can_handover_g1_026.svg](videos/can_handover_g1_026.svg) |
| can_handover_g1 | 42000153 | true | — | 2.60 (n=1) | 2e8f51547f77 | [videos/can_handover_g1_027.svg](videos/can_handover_g1_027.svg) |
| can_handover_g1 | 42000155 | true | — | 2.62 (n=1) | 757474e8f5e8 | [videos/can_handover_g1_029.svg](videos/can_handover_g1_029.svg) |
| can_handover_g1 | 42000156 | true | — | 2.66 (n=1) | 60f217d9f0cc | [videos/can_handover_g1_030.svg](videos/can_handover_g1_030.svg) |
| can_handover_g1 | 42000150 | false | timeout | 8.00 (n=1) | 321728ea7073 | [videos/can_handover_g1_024.svg](videos/can_handover_g1_024.svg) |
| can_handover_g1 | 42000157 | true | — | 2.60 (n=1) | 709fdfa54b07 | [videos/can_handover_g1_031.svg](videos/can_handover_g1_031.svg) |
| can_handover_g1 | 42000158 | true | — | 2.62 (n=1) | 3e1b835ff907 | [videos/can_handover_g1_032.svg](videos/can_handover_g1_032.svg) |
| can_handover_g1 | 42000159 | true | — | 2.70 (n=1) | 76dac9d17b1f | [videos/can_handover_g1_033.svg](videos/can_handover_g1_033.svg) |
| can_handover_g1 | 42000154 | false | timeout | 8.00 (n=1) | 8e0e25a36660 | [videos/can_handover_g1_028.svg](videos/can_handover_g1_028.svg) |
| can_handover_g1 | 42000160 | true | — | 2.60 (n=1) | f07d6e6b3acb | [videos/can_handover_g1_034.svg](videos/can_handover_g1_034.svg) |
| can_handover_g1 | 42000161 | true | — | 2.70 (n=1) | a4cd7e49ae81 | [videos/can_handover_g1_035.svg](videos/can_handover_g1_035.svg) |
| can_handover_g1 | 42000162 | true | — | 2.64 (n=1) | b8a76c5d6225 | [videos/can_handover_g1_036.svg](videos/can_handover_g1_036.svg) |
| can_handover_g1 | 42000163 | true | — | 2.62 (n=1) | 99e04f007717 | [videos/can_handover_g1_037.svg](videos/can_handover_g1_037.svg) |
| can_handover_g1 | 42000164 | true | — | 2.62 (n=1) | cf6d8ba40312 | [videos/can_handover_g1_038.svg](videos/can_handover_g1_038.svg) |
| can_handover_g1 | 42000165 | true | — | 2.62 (n=1) | 965d23a09968 | [videos/can_handover_g1_039.svg](videos/can_handover_g1_039.svg) |
| can_handover_g1 | 42000166 | true | — | 2.62 (n=1) | 9454150477a8 | [videos/can_handover_g1_040.svg](videos/can_handover_g1_040.svg) |
| can_handover_g1 | 42000170 | true | — | 2.64 (n=1) | 295daaa73dc5 | [videos/can_handover_g1_044.svg](videos/can_handover_g1_044.svg) |
| can_handover_g1 | 42000167 | false | timeout | 8.00 (n=1) | 451ee2bbb83d | [videos/can_handover_g1_041.svg](videos/can_handover_g1_041.svg) |
| can_handover_g1 | 42000171 | true | — | 2.68 (n=1) | 482fdfd53608 | [videos/can_handover_g1_045.svg](videos/can_handover_g1_045.svg) |
| can_handover_g1 | 42000168 | false | timeout | 8.00 (n=1) | ee698a70ab61 | [videos/can_handover_g1_042.svg](videos/can_handover_g1_042.svg) |
| can_handover_g1 | 42000169 | false | timeout | 8.00 (n=1) | 3c52702bb599 | [videos/can_handover_g1_043.svg](videos/can_handover_g1_043.svg) |
| can_handover_g1 | 42000172 | true | — | 2.60 (n=1) | fa2c24a04c2d | [videos/can_handover_g1_046.svg](videos/can_handover_g1_046.svg) |
| can_handover_g1 | 42000173 | true | — | 2.64 (n=1) | 48047a335d03 | [videos/can_handover_g1_047.svg](videos/can_handover_g1_047.svg) |
| can_handover_g1 | 42000174 | true | — | 2.58 (n=1) | 63d1c4cac76b | [videos/can_handover_g1_048.svg](videos/can_handover_g1_048.svg) |
| can_handover_g1 | 42000175 | true | — | 2.62 (n=1) | 67bce15fc4a5 | [videos/can_handover_g1_049.svg](videos/can_handover_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_handover_firm_squeeze.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_can --adapter-arg task_spec=nist_arena/can_handover_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=firm_squeeze -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_handover_firm_squeeze-kinema-scripted_g1_can_handover_firm_squeeze-20261213-163213",
  "suite": {
    "name": "g1_can_handover_firm_squeeze",
    "path": "suites/g1_can_handover_firm_squeeze.yaml",
    "sha256": "68674dce875d75193f13668da3400b9de417cf6f846e10ca58616d65b153aa98",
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
    "controller": "scripted_g1_can_handover_firm_squeeze",
    "controller_checksum": "cd8a663f1525311217fa197a204843d889e76b3dd79098c183f5758a181cffb5",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_handover_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode firm_squeeze",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_firm_squeeze",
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
  "started_at": "2026-12-14T00:32:13+00:00",
  "ended_at": "2026-12-14T00:32:27+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_handover_firm_squeeze.yaml",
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
    "script_mode=firm_squeeze",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 13.254,
    "trials_per_s": 3.772
  }
}
```
</details>
