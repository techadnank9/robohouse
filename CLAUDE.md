# CLAUDE.md

Read `AGENTS.md` first: it holds the working rules for this repo, which apply to Claude Code too. Then read `HANDOFF.md` (status), `TASKS.md` (pending work, claim before starting) and `docs/WORKLOG.md` (recent changes).

Quick facts:
- Python venv: `.venv` (Python 3.12). Tests: `.venv/bin/python -m pytest -q`.
- Live demo: `bash scripts/demo.sh`.
- Kinema has its own venv at `third_party/kinema/kinema-modules/.venv-kinema` (MuJoCo 3.16), driven through the process adapter.
- Push to `main` after verifying; log each change in `docs/WORKLOG.md`.

## Nebius
- Project: default-project-us-central1 (project-u00pxgejpr003et8qsz18t), region us-central1
- Use the `nebius` CLI (profile already configured). Run `nebius <service> --help` before guessing flags.
- Ask before creating or deleting paid resources (clusters, GPU nodes, disks).
