# Instructions for agents working in this repo

You are joining a live hackathon build (RoboHouse Hack, Track 3 Humanoids, submission 6:00 PM PST Dec 13 2026). Other people and agents push to `main` while you work.

## Read first, in this order
1. `HANDOFF.md`: current status, what is verified, blockers, next steps.
2. `TASKS.md`: pending tasks, owners, what is blocked. Claim one before starting.
3. `docs/WORKLOG.md`: what changed and when, newest first.
4. `CONTRACT.md`: interfaces between modules (types, results layout, adapter API).
5. `README.md`: commands and adapters.

## Before you change anything
- Run `git pull --rebase` first; others push often.
- Run `.venv/bin/python -m pytest -q`; it should be green before and after your change.
- Setup if the venv is missing: `uv venv && uv pip install -e '.[dev]' mujoco torch && bash scripts/fetch_g1.sh`.
- The Kinema adapter needs `third_party/kinema/kinema-modules/.venv-kinema` (see docs/KINEMA.md); its tests skip without it.

## Rules
- Never invent a NIST threshold. Anything we choose is `provisional: true` with `threshold_source: "provisional (hbench)"`.
- Never commit secrets. The Nebius key is read from `NEBIUS_API_KEY` at runtime only. Scan staged diffs before committing.
- Never commit `third_party/` (gitignored: downloaded models, Kinema source and its venv) or `results/` (scratch runs). Commit curated runs under `examples/` only.
- Do not claim a number you did not compute from `trials.jsonl`. Re-verify (`hbench verify <run> --sample 0`) any run you commit; a spot check with `--sample 5` overwrites `verify.json`, so finish with a full verify.
- Timing is reported, never compared by verify. Determinism holds per machine and build.
- Keep commits small and runnable. Commit messages: plain imperative summary, no AI attribution lines.

## When you finish a piece of work
1. Add a dated entry at the top of `docs/WORKLOG.md` (what changed, how it was verified, what is still open).
2. Update `HANDOFF.md` if status, blockers or next steps changed.
3. Commit and push to `main`.
