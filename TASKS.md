# Pending tasks

Updated Dec 13 2026, 13:35 PST. Deadline: submission 6:00 PM PST, live demo right after.
Claim a task by writing your name next to it, commit, and push. When it's done, move it to "Done" with a line on how you verified it, and add an entry to `docs/WORKLOG.md`.

## P0: makes or breaks the Track 3 demo

### 1. Get the NIST arena from Ultimate Bots (BLOCKED: needs a person at the event)
- Ask the Ultimate Bots team (Xenia / Vitaly Bulatov) for the NIST arena (door, lever latch, cabinets, drawers): the Unity project, or its Kinema export (`props.xml` + `task.yaml` per task).
- Also ask whether they have trained policies for those tasks (rlkit run dirs or ONNX).
- Owner: _unassigned (human)_

### 2. Benchmark the NIST arena through Kinema (blocked by 1)
- Add one entry per arena task to a new `suites/kinema_nist_arena.yaml` (template in `docs/KINEMA.md`). Source = "workshop scene"; `provisional: false` only where the exported success predicate defines the pass criterion.
- Controllers: their policies if provided; otherwise train small PPO policies with `python -m rlkit train --task-spec <task.yaml> --backend mujoco_cpu --device cpu` (the tutorial took 23 s), plus a weak baseline.
- Run with `--workers 4`, `hbench verify --sample 0`, `hbench compare`, then commit the runs to `examples/kinema_nist/` and rebuild the site.
- Owner: _agent once 1 lands_

### 3. Unity Editor on this Mac (needs the user to sign into Unity Hub)
- Install Unity 6000.3+ with URP through Unity Hub (multi-GB download; a licensed seat needs the user's Hub sign-in).
- Use it to: (a) open the arena project and export tasks with Kinema's exporter; (b) build the Kinema render server player for Unity-rendered trial videos (`renderlink`).
- Fallback if no arena: build a small door + drawer scene ourselves and export it, to prove the Unity → Kinema → hbench path.
- Owner: _user (sign-in) + agent_

## P1: strengthens the submission

### 4. Re-measure throughput, 1 vs 4 vs 8 workers, on an idle machine
- The 9.1 → 15.1 trials/s figure was measured while Codex was using CPU. Rerun on the 200-trial g1_walk suite and check the hashes are identical across all three.
- Owner: _agent_

### 5. Rehearse the demo
- `bash scripts/demo.sh` end to end. Open the site and one scorecard. Time the talk track in `docs/DEMO.md` at under 2 minutes, and fix anything rough.
- Owner: _team_

### 6. Write the submission text
- What we built vs reused, headline results (G1 walking table, curb capability edge, paired test, Kinema 50/50 vs 6/50, 675/675 reproduced, latency), known limits (sim only, provisional thresholds), repo + site links.
- Owner: _agent_

### 7. Share the results site
- https://claude.ai/artifact/KfJ9dbhAwMbWhLoa5MMQMd is private. The owner shares it from its page on claude.ai (only the owner can).
- Owner: _user_

## P2: nice to have

### 8. Turn on CI
- Run `gh auth refresh -h github.com -s workflow`, then move `ci/hbench.yml` to `.github/workflows/hbench.yml` and push.
- Owner: _user (token) + agent_

### 9. Camera-based policy + Domain Randomizer sweep
- Only meaningful with a policy that reads pixels. Lighting and texture sweeps do not change state-based policies (ours), so don't report them as robustness results for those.
- Needs: Unity Editor (task 3), the Kinema render server, and a camera policy.
- Owner: _unassigned_

### 10. Physical Unitree G1 on site (LeRobot)
- Only with an organizer present, the e-stop in reach, and the user's go-ahead. Start with a stand-still or slow-walk trial on flat ground, no pushes.
- Owner: _user decides_

### 11. Decide the fate of the ML-Agents harness
- `hbench/adapters/unity.py` + `unity/Assets/HBench/*.cs` were built before we knew Kinema is the Track 3 path. They compile but have never run in an Editor. Either mark them legacy in the README or remove them after the hackathon.
- Owner: _unassigned_

## Done (summary; details in docs/WORKLOG.md)
- Core runner, verify, compare, scorecards, stats, leaderboard, power analysis, explain (Nebius).
- Adapters: mock, mujoco_g1, g1_walk, kinema, process, unity (compile-checked only).
- G1 walking benchmark: 400 trials, 400/400 reproduced; difficulty curves; paired McNemar.
- Kinema tutorial: PPO 50/50 vs weak 6/50, 100/100 reproduced.
- Latency and control-frequency reporting; `--workers` parallel runner.
- Results site published privately; `scripts/demo.sh`; AGENTS.md, CLAUDE.md, HANDOFF.md, WORKLOG.md.
