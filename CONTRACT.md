# hbench build contract (read before touching code)

Hackathon: RoboHouse Hack, Track 3 Humanoids. Submission 6:00 PM PST today (Dec 13 2026).
Product: one command runs a humanoid through NIST style tasks in Unity with seeded trials and writes a
scorecard anyone can regenerate with the same numbers. We do NOT train anything.

## File ownership (parallel builders, do not edit files you do not own)

| Part | Owner | Files |
|---|---|---|
| 1 core | Claude | hbench/types.py, adapters/base.py, adapters/mock.py, adapters/__init__.py, suite.py, runner.py, metrics.py, manifest.py, cli.py, hashing.py |
| 2 stats + report | Codex A | hbench/stats.py, hbench/report.py, hbench/compare.py, tests/test_stats.py, tests/test_report.py |
| 3 unity | Codex B | hbench/adapters/unity.py, unity/** (C# scripts + setup doc), tests/test_unity_adapter.py |
| 4 suite + docs | Codex C | suites/*.yaml, docs/nist_tasks.md, README.md, docs/DEMO.md, tests/test_suite_files.py |

If you need something from another part, code against the interface below; do not edit their files.

## Shared types: hbench/types.py (frozen)

TaskConfig, SuiteConfig, StepInfo, TrialRaw, TrialRecord, FAILURE_REASONS, trial_seed(). Read the file.

## Results layout

```
results/<run_id>/
  trials.jsonl     # one TrialRecord.to_dict() per line
  manifest.json    # see below
  suite.yaml       # copy of the suite file used
  verify.json      # written by `hbench verify`
  scorecard.md, scorecard.html   # written by report.py
  videos/<task_id>_<trial_index>.mp4  (optional)
```

run_id format: `<suite>-<adapter>-<YYYYmmdd-HHMMSS>`.

## manifest.json keys

run_id, suite{name,path,sha256}, adapter{name, ...adapter.info()}, robot, controller,
seeds{base_seed, trials_per_task, per_task{task_id:[seeds]}}, git{commit, dirty}, platform{os, machine, cpu, gpu,
python}, packages{name:version}, started_at, ended_at, command (exact argv to regenerate),
determinism_note (string: "Unity physics determinism holds for the same build on the same machine").

## verify.json keys

run_id, checked (int), reproduced (int), drifted: [{task_id, trial_index, seed, field, original, rerun}],
badge: "reproduced" | "drifted" | "not_verified", checked_at.

## Part 2 API (Codex A must provide)

```python
# stats.py
def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]
def bootstrap_median_ci(values: list[float], iters: int = 2000, seed: int = 0) -> tuple[float, float] | None
def summarize(records: list[dict], suite: dict | None = None) -> dict
  # -> {"tasks": [{task_id, category, provisional, n, successes, success_rate, ci_low, ci_high,
  #      median_time_s, iqr_time_s:[q1,q3], time_ci:[lo,hi]|None, falls_mean, failures:{reason:count}}],
  #     "categories": [{category, n_tasks, score, ...}], "overall": {score, n_tasks, n_trials},
  #     "failures": {reason: count}}
# report.py
def write_report(run_dir: str | Path) -> tuple[Path, Path]   # reads trials.jsonl, manifest.json, verify.json(optional) -> (md, html)
# compare.py
def compare_runs(run_a: str | Path, run_b: str | Path, out: str | Path | None = None) -> Path  # writes compare.md + compare.html
```

HTML is a single self contained file: inline CSS, inline SVG chart, no network, no external JS.
Every rate shows n and its Wilson 95% interval. Provisional tasks tagged. Footer: regenerate command + manifest.

## Part 3 API (Codex B must provide)

`hbench/adapters/unity.py`: `class UnityAdapter` implementing SimAdapter (see adapters/base.py), constructor
kwargs: `build_path: str | None = None` (None = connect to running Editor), `port: int = 5004`,
`no_graphics: bool = True`, `capture_video: bool = False`, `video_dir: str | None = None`, `time_scale: float = 1.0`.
Uses `mlagents_envs` (UnityEnvironment + SideChannel) to send {scene, seed, task params, timeout} and receive
the per trial event log + final state JSON. Lazy import of mlagents_envs so the package works without it.
Unity side C# in `unity/`: seeding (`Random.InitState`), `Physics.simulationMode = Script`, fixed dt, manual
`Physics.Simulate`, event detection (fall by torso height / non-foot contact, timeout, out of bounds,
task success), JSON result over a side channel, optional frame capture. Assume nothing about which humanoid
or controller: expose hooks/interfaces.

## Part 1 API (Claude provides)

```python
suite.load_suite(path) -> SuiteConfig
runner.run_suite(suite, adapter, out_dir, resume_run_id=None, only=None) -> Path  # run dir
runner.run_trial(adapter, task, seed, trial_index, run_id) -> TrialRecord  # never raises; crash -> failure_reason="crash"
hashing.state_hash(final_state: dict, decimals: int = 4) -> str
manifest.build_manifest(...) -> dict
cli: hbench run|report|verify|compare
```

## Rules

- Python 3.10+, stdlib + pyyaml only in core. numpy NOT required.
- Never invent a NIST threshold. Anything we define ourselves: `provisional: true`.
- Each task carries `source` (URL or "workshop scene").
- Keep it runnable. Run `uv run pytest -q` before finishing.
- Do not git commit. Claude commits.
