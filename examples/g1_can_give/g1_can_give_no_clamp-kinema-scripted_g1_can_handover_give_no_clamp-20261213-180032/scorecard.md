# Humanoid benchmark — g1_can_give_no_clamp

Robot: g1 · Controller: scripted_g1_can_handover_give_no_clamp · Suite: g1_can_give_no_clamp · Run: g1_can_give_no_clamp-kinema-scripted_g1_can_handover_give_no_clamp-20261213-180032 · Date: 2026-12-14T02:00:32+00:00

50/50 reproduced exactly (n=50)

## Overall score

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

Scores are unweighted means of measured task success rates; unrun tasks are excluded. Aggregate brackets are means of task Wilson bounds, not a confidence interval for the aggregate. Task intervals are Wilson 95% CIs. Times use successful trials only; IQR shows Q1–Q3 (linear interpolation).

## manipulation

0.0% [mean Wilson bounds 0.0%, 7.1%] (n=1 measured tasks; n=50 trials; n=1 planned tasks)

| Task | n | Success rate [95% CI] | Median time, seconds (IQR) | Falls/trial | Source | Status |
|---|---|---|---|---|---|---|
| can_give_g1 | n=50 | 0.0% [0.0%, 7.1%] (n=50) | — (n=0) | 0.00 (n=50) | hbench stand-in (not the official arena) | provisional |


## Failure breakdown

| Failure reason | Count |
|---|---|
| timeout | 50 (n=50 trials) |


## Failure gallery

50 failed trials have trace SVGs in `videos/`.

## Latency and throughput

| Task | Policy ms/tick (mean) | Physics ms/tick | Control Hz achievable | Real-time factor | Trials |
|---|---|---|---|---|---|
| can_give_g1 | 0.204 (p99 max 0.291) | 2.715 | 343 vs 50.0 required | 6.9× | n=50 |

Run throughput: 2.288 trials/s with 4 worker(s), 50 trials in 21.855 s.


<details><summary>Per-trial observations (n=50)</summary>

| Task | Seed (n=1/trial) | Success (n=1) | Reason | Time, seconds | State hash | Video |
|---|---|---|---|---|---|---|
| can_give_g1 | 42000126 | false | timeout | 10.00 (n=1) | b428b9aadddd | [videos/can_give_g1_000.svg](videos/can_give_g1_000.svg) |
| can_give_g1 | 42000128 | false | timeout | 10.00 (n=1) | 2ee84d1125a3 | [videos/can_give_g1_002.svg](videos/can_give_g1_002.svg) |
| can_give_g1 | 42000127 | false | timeout | 10.00 (n=1) | 315297752ef1 | [videos/can_give_g1_001.svg](videos/can_give_g1_001.svg) |
| can_give_g1 | 42000129 | false | timeout | 10.00 (n=1) | 92eed2f73596 | [videos/can_give_g1_003.svg](videos/can_give_g1_003.svg) |
| can_give_g1 | 42000130 | false | timeout | 10.00 (n=1) | e6dc372f1849 | [videos/can_give_g1_004.svg](videos/can_give_g1_004.svg) |
| can_give_g1 | 42000131 | false | timeout | 10.00 (n=1) | 762040f7f818 | [videos/can_give_g1_005.svg](videos/can_give_g1_005.svg) |
| can_give_g1 | 42000132 | false | timeout | 10.00 (n=1) | ae22b3b8b977 | [videos/can_give_g1_006.svg](videos/can_give_g1_006.svg) |
| can_give_g1 | 42000133 | false | timeout | 10.00 (n=1) | 5be9284c42fe | [videos/can_give_g1_007.svg](videos/can_give_g1_007.svg) |
| can_give_g1 | 42000134 | false | timeout | 10.00 (n=1) | 82429d41a99b | [videos/can_give_g1_008.svg](videos/can_give_g1_008.svg) |
| can_give_g1 | 42000135 | false | timeout | 10.00 (n=1) | ebb60f8cc4cd | [videos/can_give_g1_009.svg](videos/can_give_g1_009.svg) |
| can_give_g1 | 42000136 | false | timeout | 10.00 (n=1) | 7fa84afec8ee | [videos/can_give_g1_010.svg](videos/can_give_g1_010.svg) |
| can_give_g1 | 42000137 | false | timeout | 10.00 (n=1) | ad300f928f91 | [videos/can_give_g1_011.svg](videos/can_give_g1_011.svg) |
| can_give_g1 | 42000138 | false | timeout | 10.00 (n=1) | ea11682b244f | [videos/can_give_g1_012.svg](videos/can_give_g1_012.svg) |
| can_give_g1 | 42000139 | false | timeout | 10.00 (n=1) | 2d322ece32c1 | [videos/can_give_g1_013.svg](videos/can_give_g1_013.svg) |
| can_give_g1 | 42000141 | false | timeout | 10.00 (n=1) | e4e42e22efea | [videos/can_give_g1_015.svg](videos/can_give_g1_015.svg) |
| can_give_g1 | 42000140 | false | timeout | 10.00 (n=1) | 829b62523e05 | [videos/can_give_g1_014.svg](videos/can_give_g1_014.svg) |
| can_give_g1 | 42000142 | false | timeout | 10.00 (n=1) | d864bb99a64c | [videos/can_give_g1_016.svg](videos/can_give_g1_016.svg) |
| can_give_g1 | 42000143 | false | timeout | 10.00 (n=1) | c767fa324619 | [videos/can_give_g1_017.svg](videos/can_give_g1_017.svg) |
| can_give_g1 | 42000144 | false | timeout | 10.00 (n=1) | eaa46f984e91 | [videos/can_give_g1_018.svg](videos/can_give_g1_018.svg) |
| can_give_g1 | 42000145 | false | timeout | 10.00 (n=1) | 155389d8a2b6 | [videos/can_give_g1_019.svg](videos/can_give_g1_019.svg) |
| can_give_g1 | 42000146 | false | timeout | 10.00 (n=1) | 9f3eea1e1779 | [videos/can_give_g1_020.svg](videos/can_give_g1_020.svg) |
| can_give_g1 | 42000147 | false | timeout | 10.00 (n=1) | 8438588e418e | [videos/can_give_g1_021.svg](videos/can_give_g1_021.svg) |
| can_give_g1 | 42000149 | false | timeout | 10.00 (n=1) | 5692c5e0aa86 | [videos/can_give_g1_023.svg](videos/can_give_g1_023.svg) |
| can_give_g1 | 42000148 | false | timeout | 10.00 (n=1) | 37c2d0a4f7d0 | [videos/can_give_g1_022.svg](videos/can_give_g1_022.svg) |
| can_give_g1 | 42000150 | false | timeout | 10.00 (n=1) | 5ddbdfcd6959 | [videos/can_give_g1_024.svg](videos/can_give_g1_024.svg) |
| can_give_g1 | 42000151 | false | timeout | 10.00 (n=1) | 9f869a53667b | [videos/can_give_g1_025.svg](videos/can_give_g1_025.svg) |
| can_give_g1 | 42000153 | false | timeout | 10.00 (n=1) | ea46452b7332 | [videos/can_give_g1_027.svg](videos/can_give_g1_027.svg) |
| can_give_g1 | 42000152 | false | timeout | 10.00 (n=1) | af94edc54166 | [videos/can_give_g1_026.svg](videos/can_give_g1_026.svg) |
| can_give_g1 | 42000154 | false | timeout | 10.00 (n=1) | 924dc713e9ee | [videos/can_give_g1_028.svg](videos/can_give_g1_028.svg) |
| can_give_g1 | 42000155 | false | timeout | 10.00 (n=1) | edd63360b1fc | [videos/can_give_g1_029.svg](videos/can_give_g1_029.svg) |
| can_give_g1 | 42000157 | false | timeout | 10.00 (n=1) | ed9c3cf2e264 | [videos/can_give_g1_031.svg](videos/can_give_g1_031.svg) |
| can_give_g1 | 42000156 | false | timeout | 10.00 (n=1) | 6e96f810bd6c | [videos/can_give_g1_030.svg](videos/can_give_g1_030.svg) |
| can_give_g1 | 42000158 | false | timeout | 10.00 (n=1) | 3564effc1e7d | [videos/can_give_g1_032.svg](videos/can_give_g1_032.svg) |
| can_give_g1 | 42000159 | false | timeout | 10.00 (n=1) | 0e89e39aab77 | [videos/can_give_g1_033.svg](videos/can_give_g1_033.svg) |
| can_give_g1 | 42000160 | false | timeout | 10.00 (n=1) | cb8ee0c257f8 | [videos/can_give_g1_034.svg](videos/can_give_g1_034.svg) |
| can_give_g1 | 42000161 | false | timeout | 10.00 (n=1) | 9a9955793bae | [videos/can_give_g1_035.svg](videos/can_give_g1_035.svg) |
| can_give_g1 | 42000162 | false | timeout | 10.00 (n=1) | 27952f27b2b4 | [videos/can_give_g1_036.svg](videos/can_give_g1_036.svg) |
| can_give_g1 | 42000163 | false | timeout | 10.00 (n=1) | 12d4f863cb5e | [videos/can_give_g1_037.svg](videos/can_give_g1_037.svg) |
| can_give_g1 | 42000165 | false | timeout | 10.00 (n=1) | 70fd28d3d3b4 | [videos/can_give_g1_039.svg](videos/can_give_g1_039.svg) |
| can_give_g1 | 42000164 | false | timeout | 10.00 (n=1) | 6e1f12033b5a | [videos/can_give_g1_038.svg](videos/can_give_g1_038.svg) |
| can_give_g1 | 42000166 | false | timeout | 10.00 (n=1) | 14bb8bb5a9b9 | [videos/can_give_g1_040.svg](videos/can_give_g1_040.svg) |
| can_give_g1 | 42000167 | false | timeout | 10.00 (n=1) | ca8d28e65d59 | [videos/can_give_g1_041.svg](videos/can_give_g1_041.svg) |
| can_give_g1 | 42000168 | false | timeout | 10.00 (n=1) | 4afb467d3277 | [videos/can_give_g1_042.svg](videos/can_give_g1_042.svg) |
| can_give_g1 | 42000169 | false | timeout | 10.00 (n=1) | 241285d27c1e | [videos/can_give_g1_043.svg](videos/can_give_g1_043.svg) |
| can_give_g1 | 42000170 | false | timeout | 10.00 (n=1) | fcf633bea8b5 | [videos/can_give_g1_044.svg](videos/can_give_g1_044.svg) |
| can_give_g1 | 42000171 | false | timeout | 10.00 (n=1) | dfa85c7497b0 | [videos/can_give_g1_045.svg](videos/can_give_g1_045.svg) |
| can_give_g1 | 42000172 | false | timeout | 10.00 (n=1) | 298bf40c3acb | [videos/can_give_g1_046.svg](videos/can_give_g1_046.svg) |
| can_give_g1 | 42000173 | false | timeout | 10.00 (n=1) | 59d8c8a15599 | [videos/can_give_g1_047.svg](videos/can_give_g1_047.svg) |
| can_give_g1 | 42000174 | false | timeout | 10.00 (n=1) | f9984b251214 | [videos/can_give_g1_048.svg](videos/can_give_g1_048.svg) |
| can_give_g1 | 42000175 | false | timeout | 10.00 (n=1) | c15eb7532757 | [videos/can_give_g1_049.svg](videos/can_give_g1_049.svg) |

</details>

## Regenerate

```sh
hbench run --suite suites/g1_can_give_no_clamp.yaml --adapter kinema --workers 4 --out /private/tmp/claude-501/s/710040545391/scratchpad/hb_give --adapter-arg task_spec=nist_arena/can_give_g1/task.yaml --adapter-arg run_dir= --adapter-arg script=g1_can_handover --adapter-arg script_mode=give_no_clamp -q
```

<details><summary>Full manifest JSON</summary>

```json
{
  "run_id": "g1_can_give_no_clamp-kinema-scripted_g1_can_handover_give_no_clamp-20261213-180032",
  "suite": {
    "name": "g1_can_give_no_clamp",
    "path": "suites/g1_can_give_no_clamp.yaml",
    "sha256": "15a8ec5df52b47b9417253e6f2b5b0418dc3c276ec77e869ac7e549c64dc8257",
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
    "controller": "scripted_g1_can_handover_give_no_clamp",
    "controller_checksum": "7cbff5157c9ba7f6c5e9449ec2b47ecafb7ef66de2ab869bb292b7e4ccec593d",
    "robot": "g1",
    "fixed_dt": 0.02,
    "adapter_kwargs": {
      "cmd": "~/workspace/robohouse-push/third_party/kinema/kinema-modules/.venv-kinema/bin/python ~/workspace/robohouse-push/examples/kinema_shim/kinema_shim.py --task-spec nist_arena/can_give_g1/task.yaml --run-dir '' --script g1_can_handover --script-mode give_no_clamp",
      "host": null,
      "port": null,
      "mode": "trial",
      "timeout_s": 120.0
    }
  },
  "robot": "g1",
  "controller": "scripted_g1_can_handover_give_no_clamp",
  "controller_checksum": "7cbff5157c9ba7f6c5e9449ec2b47ecafb7ef66de2ab869bb292b7e4ccec593d",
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
      "can_give_g1": [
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
  "started_at": "2026-12-14T02:00:32+00:00",
  "ended_at": "2026-12-14T02:00:54+00:00",
  "command": [
    "hbench",
    "run",
    "--suite",
    "suites/g1_can_give_no_clamp.yaml",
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
    "script_mode=give_no_clamp",
    "-q"
  ],
  "determinism_note": "Unity physics determinism holds for the same build on the same machine. Reruns on a different build, OS, or CPU may legitimately drift.",
  "throughput": {
    "workers": 4,
    "trials": 50,
    "wall_s": 21.855,
    "trials_per_s": 2.288
  }
}
```
</details>
