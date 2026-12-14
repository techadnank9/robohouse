# HANDOFF: hbench (RoboHouse Hack, Track 3 Humanoids)

Status as of Dec 13 2026, ~1:30 PM PST. Agents: also read AGENTS.md (rules), TASKS.md (pending work) and docs/WORKLOG.md (recent changes). Submission deadline 6:00 PM, live demo right after.

## Dex3 one-hand can handover (Dec 13, working tree only)
- `nist_arena/can_hand_g1_dex3/` + `examples/kinema_shim/g1_dex3_handover.py`: right-hand side grasp with real colliding thumb/index/middle fingers, upright carry, supported release and initial retraction. Left arm relaxed; existing brace retained.
- Full **50/50** (Wilson 95% **92.9–100%**) vs open fingers **0/50** (**0–7.1%**); **100/100 fully reproduced**. Runs `examples/g1_dex3_can_handover/`; renders/commands/limits `docs/G1_DEX3_HANDOVER.md`.
- Live: `scripts/unity_live.py dex3`; successful episode observed. Optional room trajectory `.codex-logs/dex3/room_export/traj_dex3.json` (finger meshes + receiver track); dressed-room video not rendered. Braced exact-state scripted simulation, not hardware or a human receiver model. No commit/push.

## Dressed can render (Dec 13, working tree only)
- `unity_real_scene/g1_can_handover_real_scene.mp4` and `still_can.jpg`: successful seed-42 can clamp handover in Kaushik's dressed room, generic red/white/silver can with no branding.
- README includes rebuild commands; `.codex-logs/real_scene_report.md` records export, visual checks and test limitations. No release; avatar is render-only. No commit/push per user request.

## Can BC + DAgger export (Dec 13, working tree only)
- Selected neural policy: **31/50 (62%) closed-loop successes on fresh seeds 50000–50049**, original `nist_arena/can_handover_g1/task.yaml`. Above the 50% export milestone; below the 70% target. No hardware or GPU result claimed.
- Native rlkit checkpoint: `.codex-logs/bc/can/export/ckpt/final.pt`; H200 command: `.codex-logs/bc/can/finetune_h200.sh`; full evidence and mug-v3–v6 reconstruction: `.codex-logs/bc_report.md`.
- DAgger plus anticipatory plateau targets resolves some hidden expert-timer stalls. Native `--init-from` smoke passed; exported and loaded actors match exactly on 512 observations. Next: H200 PPO and fresh-seed CPU/Warp evaluation. No commit/push; excluded scene/learn directories untouched.

## Cup PPO experiment (Dec 13, working tree only)
- `nist_arena/cup_handover_g1_learn/` preserves mug physics, resets and the original success predicate; dense reach/contact/lift/carry shaping replaces oversized potential terms.
- Short CPU PPO improves reach/return, but learned pickup/hold is still unproven (0/16 on fixed-seed evaluation). Do not describe the new policy as a successful handover controller.
- Evidence, limitations and exact next GPU command: `.codex-logs/policy_report.md`; checkpoints and diagnostic trials: `.codex-logs/policy_runs/`. No commits/pushes per user request. Separate BC work is tracked as B7 in TASKS.md.

## What it is
`hbench`: one command runs a humanoid through seeded NIST-style tasks and writes a scorecard anyone can rerun to the same numbers. Pitch: "Humanoid claims are marketing videos. This is a results file you can rerun." We benchmark existing controllers; we do not train anything.

## Where things are
- Repo: https://github.com/techadnank9/robohouse (branch `main`). Local: `~/Documents/robohouse-hbench`
- Results site (private until shared from claude.ai): https://claude.ai/artifact/KfJ9dbhAwMbWhLoa5MMQMd
- Live demo, 13 s, no Unity: `bash scripts/demo.sh`
- Setup: `uv venv && uv pip install -e '.[dev]' mujoco torch && bash scripts/fetch_g1.sh`

## What works (verified)
- CLI: `hbench run | report | verify | compare | explain | power | leaderboard`
- `verify` reruns every seed and diffs a hash of the final state. 575/575 real-physics trials reproduce exactly.
- Scorecard (one offline HTML file): every rate shows n plus a Wilson 95% interval, difficulty curves, failure gallery, trial videos, manifest and regenerate command.
- Compare: per-task paired exact McNemar test (same seeds for both controllers) plus unpaired Fisher.
- Adapters:
  - `mock`: synthetic, for tests.
  - `mujoco_g1`: Unitree G1 standing; push and slope tasks.
  - `g1_walk`: Unitree's pretrained RL walking policy (unitree_rl_gym, unmodified) on seeded curb, ramp, step field and push terrain.
  - `unity`: ML-Agents side channel plus C# harness. Compiles with 0 errors via `ci/csharp-check`, but never run in a real Editor.
  - `process`: JSON-lines bridge over stdio or TCP, for ROS or a vendor API.
- `explain`: LLM-written failure analysis via Nebius AI Studio, labelled on the scorecard. Needs `NEBIUS_API_KEY` in the environment; never commit it.
- 73 tests pass: `.venv/bin/python -m pytest -q`

## Headline results (g1_walk, MuJoCo sim, 40 trials per task)
- Curbs: 100% below 3.8 cm, 0% above 5.5 cm. Ramps: 100% up to 9.3°, 44% beyond. Pushes: survives up to ~190 N.
- 0.8 vs 0.5 m/s command on curbs: 28/40 vs 19/40. Paired McNemar p=0.004 (9 seeds only the fast command passed, 0 the reverse); unpaired Fisher gives p=0.07 and misses it.
- All thresholds and ranges are ours (`provisional: true`). NIST publishes the task list but no pass criteria (`docs/nist_source.md`).

## Kinema (Unity's Track 3 pipeline): integrated
- Organizer Track 3 doc: Unity's Kinema = Unity authors/renders, Python runs MuJoCo. NIST arena (door, lever latch, cabinets, drawers) is built in Unity by the organizers. Sponsors OK'd keeping our repo public.
- Kinema zip unpacked to `third_party/kinema/kinema-modules` (gitignored) with its own venv `.venv-kinema` (py3.12, mujoco 3.16).
- `--adapter kinema` + `suites/kinema_tutorial*.yaml`: trained PPO 50/50 vs weak policy 6/50, 100/100 reproduced. Next: get the NIST arena export (props.xml + task.yaml) from the Ultimate Bots team, add one suite entry per task (docs/KINEMA.md), train or get policies.
- Track 3 judging (per doc) rewards a benchmark score vs a baseline AND measured latency/frequency with before/after numbers: scorecards now have a latency section; `--workers N` gives throughput before/after with identical hashes.

## Blocked on organizers (updated)
1. ANSWERED: control path is Kinema (Python MuJoCo), not ML-Agents. Still need the NIST arena export files from Ultimate Bots.
2. A Linux machine to run on. The Nebius key we have is inference-only; it cannot create VMs.
3. Someone with a Unity Editor and license to make the Linux build. Then run `bash scripts/nebius_setup.sh` and `bash scripts/nebius_run.sh <build.x86_64>`.

## Gotchas
- The gh token lacks `workflow` scope, so CI lives at `ci/hbench.yml`. Run `gh auth refresh -s workflow`, then move it to `.github/workflows/`.
- `mlagents-envs` needs Python 3.10 plus a workaround for its grpcio pin (README "Unity install notes").
- Video capture is slow (~7 s per trial). Run big stats runs without video and a small run with `--adapter-arg capture_video=true`.
- After a verify on a video run, pass `--adapter-arg capture_video=false`.
- Rebuild the site: `.venv/bin/python scripts/build_site.py`, then republish the `site/` folder.

## Key files
`CONTRACT.md` (interfaces), `README.md`, `docs/DEMO.md` (talk track), `docs/STATISTICS.md`, `docs/nist_tasks.md` (NIST traceability), `suites/*.yaml`, `examples/` (committed runs).
