# Pending tasks: three lanes

Updated Dec 13 2026, 13:45 PST. Submission 6:00 PM PST, live demo right after. Code freeze at **5:15 PM**.

| Lane | Owner | Owns | Delivers to |
|---|---|---|---|
| A. Unity + NIST arena | **Kaushik** | Unity Editor, arena scene, Kinema exports, Unity video | Lane B (task files), Lane C (exports + video) |
| B. Policies + latency | **Adnan** (+ Claude/Codex) | trained controllers per arena task, latency before/after | Lane C (run dirs, latency numbers) |
| C. Harness, MuJoCo wrap, demo | **Adnan** (+ Claude/Codex) | hbench, MuJoCo arena wrap, suites, verify, site, demo, submission | the jury |

Rules for everyone: `git pull --rebase` before you start, push small commits to `main`, tick your boxes here, and add a line to `docs/WORKLOG.md` when something lands. Ask in the team chat before editing another lane's files.

## The handoff contract (agree on this first, by 2:15 PM)

Kaushik exports each arena task with Kinema's exporter into this layout and commits it:

```
nist_arena/
  door/            props.xml  task.yaml  meshes/*.obj  props.unity.json
  lever_latch/     same files
  cabinet/         same files
  drawer/          same files
  README.md        robot used, Unity version, scene name, what "success" means per task
```

- **Robot:** `robot: panda` (bundled, trains in minutes on CPU) for the manipulation tasks. `robot: g1` / `g1_with_hands` is supported by Kinema but is unlikely to get a working policy today.
- **Make tasks discriminate:** place each station so the robot's home pose does not already almost solve it (our stand-in lever latch is a 50/50-for-everyone ceiling for exactly that reason).
- **Success:** every `task.yaml` must have a `success:` predicate (e.g. drawer slide joint > 0.20 m held 10 steps, door hinge > 60°). It is the pass criterion hbench reports, so write down where each threshold came from.
- **Seeding:** a `reset:` with `joint_noise` and/or `KinemaSpawnRegion`, so seeded trials differ.
- **Self-check before pushing:** `python -m scene2mjcf check nist_arena/<task>` (round trip), `python -m taskdef inspect --task-spec nist_arena/<task>/task.yaml` (parses and compiles), and `python scripts/check_arena_export.py nist_arena` (robot not touching props at home, success not already true, the prop joint CAN reach success, handle within reach), all in the Kinema venv.
- **Reference:** `nist_arena_standin/` is a complete working example of this layout (look at its task.yaml files). Gotcha it already caught: MJCF hinge ranges are in DEGREES by default.

Lane B writes trained policies to `third_party/kinema/kinema-modules/runs/<task>_<variant>/` (rlkit run dirs; `third_party/` is gitignored, so share them as a zip or Drive link) and the latency numbers to `docs/LATENCY.md`.

---

## NOW (submission = running on the physical G1)
- [x] **R1. `g1_real` adapter** (Adnan, 16:00): Unitree's walking policy on the real G1 through their deploy_real logic, hbench trials, safety gates; MuJoCo dry run 15/15; 4 safety tests. Runbook `docs/G1_REAL.md`. NOT yet run on hardware.
- [x] **R1b. `g1_handover` drink hand-over** (Adnan, 16:15): scripted IK waypoints, right arm via rt/arm_sdk (legs never commanded), optional Dex3, operator gates + scoring; preview 5/5, 5 tests; runbook `docs/G1_HANDOVER.md`; preview video. NOT yet run on hardware.
- [ ] **R2. Confirm with organizers:** Dex3 hands or not; rt/arm_sdk allowed while standing; G1 variant (29-DoF `hg` layout needed), debug-mode low-level access over Ethernet, hoist/gantry available, when we get robot time. (whoever is at the robot)
- [ ] **R3. First hardware session** with an organizer: `--only step_in_place --trials 3` on the hoist, then walk_slow, then walk_forward (runbook section 2). Laptop needs `.venv-g1real` (this Mac has it).
- [ ] **R4. Commit the physical run** to `examples/g1_real_physical/`, compare with the sim run (`hbench compare`), add to README / site / talk track.

## Lane A: Kaushik (Unity + NIST arena)

- [x] **A8. Dressed can handover render** (Codex scene, Dec 13, working tree only): successful can trajectory, generic red/white/silver can in Kaushik's room, 1080p video/still and close inspection; README + `.codex-logs/real_scene_report.md`. No commit/push; policy files excluded. Clamp only, no release.

- [x] **A1. Unity 6000.3+ Editor with URP** installed and licensed (Unity Hub). _by 2:15_ Done 1:50: Editor 6000.7.0f1, URP 17.7.0, macOS M4.
- [ ] **A2. Get the NIST arena scene** from the Ultimate Bots team (door, lever latch, cabinets, drawers). Ask too whether they have trained policies or reference success criteria. _by 2:15_
- [x] **A3. Add the Kinema Unity packages** to the project as `file:` dependencies: `01_unity_scene_to_mjcf/unity` (exporter), plus `06_unity_render_server/unity` if doing A6. Sources are in the Kinema zip (organizer Track 3 doc, "Files" section).
- [ ] **A4. Author one task per arena station** (drawer + lever latch done as hbench-built stand-ins, 2:00; cabinet and door open; official arena scene not received) with `KinemaTaskAuthoring`: action kind, observations, a `success` term and resets. Start with the **drawer** (simplest: one slide joint), then lever latch, cabinet, door.
- [ ] **A5. Export and commit** (drawer + lever_latch pushed 2:05, see `nist_arena/README.md`) each task to `nist_arena/<task>/` per the contract. Run the two self-checks first. **First export (drawer) pushed by 3:00 PM**, so Lanes B and C can start for real.
- [ ] **A6. (stretch) Unity-rendered video:** build the Kinema render server player (`renderlink`, module 6) and render a few hbench trials (poses from `trials.jsonl` replays). Get the Ultimate Bots team's OK before publishing screenshots or video of their packages.
- [ ] **A7. Note what broke** in Kinema or Domain Randomizer (machine, Unity version, error text) for Unity's feedback request.

Fallback if the official arena doesn't arrive by 2:30: build a minimal drawer + lever scene yourself (box + ConfigurableJoint slide, box + HingeJoint), export it the same way, and mark it in `nist_arena/README.md` as "hbench-built stand-in, not the official arena".

## Lane B: policies + latency (owner: Adnan + agents)

- [x] **B8. Dex3 natural one-hand can handover** (Codex, Dec 13, uncommitted): new colliding-hand task, pose IK/finger controller, inspected renders, full 50/50 vs open fingers 0/50, 100/100 fully reproduced. Unity live successful episode; optional room trajectory exported. Docs `docs/G1_DEX3_HANDOVER.md`. Braced scripted sim; no commit/push; excluded paths untouched.

- [ ] **B7. Can behavioral cloning + DAgger + PPO initialization** (Codex BC, Dec 13): exported native neural policy, 31/50 (62%) on fresh seeds; 70% target remains open. Checkpoint `.codex-logs/bc/can/export/ckpt/final.pt`; exact H200 command and evidence in `.codex-logs/bc_report.md`. No commit/push; B6 and scene files untouched.

- [ ] **B6. Cup PPO diagnosis + learn variant** (Codex, claimed Dec 13): diagnosis/variant/matched CPU evidence completed in working tree; learned reaching but pickup still open (0/16). Report `.codex-logs/policy_report.md`. User requests no commit/push.

Setup: the Kinema venv at `third_party/kinema/kinema-modules/.venv-kinema` (see `docs/KINEMA.md`). If your machine lacks it, recreate it with the install order in the Kinema README (Python 3.12, `mujoco==3.16.0`).

- [x] **B1. Warm up on the tutorial** (already working): `python -m rlkit train --task-spec 01_unity_scene_to_mjcf/examples/tutorial_reach/task.yaml --backend mujoco_cpu --device cpu --envs 64 --iters 150 --run-name reach` reaches 100% success in about 23 s. _now_
- [x] **B2. Policy per arena task** (done by Lane C at 14:20 for both Unity exports + 4 stand-in stations: `runs/unity_{drawer,lever_latch}_{strong,weak}`, `runs/standin_*`; ~65 s per strong policy on CPU. B4/lever redesign still open), as soon as each export lands. For each task train a **strong** policy (enough iterations to plateau) and a **weak baseline** (e.g. 25 iterations), same seed, same settings; record iterations and train time. Use a Nebius GPU box with `--backend mjwarp --device cuda` if CPU is too slow (needs a CUDA machine; our Nebius key can't create VMs, so ask organizers for compute). Expect drawer/lever with Panda to be feasible today; a G1 door policy is not.
- [x] **B3. Latency before/after (Track 3 judging asks for this explicitly).** On one trained policy, measure per-step inference latency and control-loop Hz for: (a) PyTorch eager, (b) ONNX export via `python -m policydeploy` + onnxruntime, (c) optionally Unity's in-engine ONNX runtime (module 5) if Kaushik's Editor is up. Same machine, same inputs, 1,000+ calls; report mean, p50, p99 and the max-abs-diff of actions between (a) and (b). Write the table to `docs/LATENCY.md`.
- [ ] **B4. (stretch) Sim-to-sim check:** evaluate the same policy on the `mujoco_cpu` vs `mjwarp` backend and report the success-rate difference (needs CUDA).
- [x] **B5. Run dir names** (all policies trained by Lane C: `runs/standin_*`, `runs/v2_*`, `runs/v5_*`) (team chat, or a line in `docs/WORKLOG.md`) so they go into the suites.

## Lane C: Adnan + Claude/Codex (harness, MuJoCo wrap, demo)

- [x] **C1. MuJoCo-native arena stand-in** (done 13:55: `nist_arena_standin/` drawer, lever_latch, cabinet, door; generator `scripts/make_nist_standin.py`; all 4 pass the checker) (start now; don't wait on A): a small MJCF with a drawer (slide), lever latch (hinge), cabinet door (hinge) and room door (hinge), with the Panda from Kinema's bundled robot, plus matching `task.yaml` files in the exact Lane A layout under `nist_arena_standin/`. This lets B and C run the full pipeline before Kaushik's export arrives, and becomes the fallback if it never does. Clearly labelled "stand-in, not the official NIST arena".
- [x] **C1b. Stand-in benchmarked** (14:00): strong vs weak PPO per station, 50 trials, 400/400 reproduced. cabinet 50 vs 2, door 49 vs 0, drawer 41 vs 0, lever 50 vs 50 (ceiling: lever is directly under the Panda's home pose). Policies in `third_party/kinema/kinema-modules/runs/standin_*` (~55 s each on CPU).
- [x] **C2. Validate every export when it lands** (14:15: Kaushik's drawer + lever_latch pass all checks) (tool ready: `third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/check_arena_export.py nist_arena`; Kaushik can run it himself before pushing) (MuJoCo wrap): load `props.xml` composed with the robot (`python -m scene2mjcf compose`), check it compiles in MuJoCo 3.16, check that the `success` predicate can trigger (scripted joint motion), and check that seeded resets actually vary. Report problems back to Kaushik within 15 minutes of each push.
- [x] **C3. Suites** (`suites/kinema_nist_unity*.yaml` for Kaushik's exports): one entry per exported task, `source: "workshop scene"`; `provisional: false` only where the threshold comes from the export or the organizers.
- [x] **C4. Benchmark runs** (15:40, rebuilt on Kaushik's v2 + G1 exports; v1 drawer results WITHDRAWN (exploit: opened without the bar). Panda `examples/kinema_nist_unity/`: drawer 50/50 vs 0/50, lever 50/50 vs 46/50. G1 `examples/kinema_nist_g1/`: drawer 50/50 vs 38/50, lever 50/50 vs 0/50, plus the 4-level dose-response suite): strong vs weak policy per task, 50 trials each, `--workers 4`, `hbench verify --sample 0`, `hbench compare` (paired McNemar), commit to `examples/kinema_nist/`.
- [x] **C5. Latency in the scorecards:** (done: per-trial latency on scorecards, Jason's tables in README + site front page; idle 1/4/8-worker re-measure skipped) fold Jason's `docs/LATENCY.md` before/after table into the README and the site. Re-measure hbench throughput at 1 / 4 / 8 workers on an idle machine, checking hashes are identical.
- [x] **C6. Rebuild and republish the site** (14:40: front page now has Unity→Kinema + stand-in table and latency before/after; `scripts/demo.sh` runs the Unity drawer first, 25 s total) (`scripts/build_site.py`) with the arena results; update `scripts/demo.sh` to include one arena task.
- [x] **C7. Submission text + 2-minute talk track** (14:40: `docs/SUBMISSION.md`, timed table at the top of `docs/DEMO.md`; rehearse at 5:15) (README "Headline results", `docs/DEMO.md`); rehearse at 5:15.
- [ ] **C8. Share the results site** from claude.ai (owner only): https://claude.ai/artifact/KfJ9dbhAwMbWhLoa5MMQMd
- [ ] **C9. (optional) CI:** `gh auth refresh -h github.com -s workflow`, then move `ci/hbench.yml` to `.github/workflows/`.

## Timeline

| Time | Milestone |
|---|---|
| 2:15 PM | A1/A2 done (Editor + arena scene in hand), handoff contract agreed. C1 stand-in pushed. B1 done. |
| 3:00 PM | First real export (drawer) in `nist_arena/`. C2 validated it. B2 training on it. |
| 4:00 PM | 2+ arena tasks exported; strong + weak policies for them; first arena benchmark run verified. B3 latency table done. |
| 4:45 PM | All available tasks benchmarked, compared, committed. Site rebuilt. |
| 5:15 PM | Code freeze. Demo rehearsal. |
| 5:45 PM | Submit (15 min slack). |

If the official arena isn't in hand by **3:30 PM**, the demo uses the C1 stand-in for the arena tasks (labelled as such) plus the G1 walking results, which already stand on their own.

## Parked (not today unless someone has spare time)
- G1 can pick-up / handover (owner: Adnan; `nist_arena_standin/can_*_g1`): compile and pass the export checker's load checks; compound success (lift + both-wrist contact) is not auto-checked; no passing policy on CPU (0% at 170 iterations). Needs a CUDA box (`--backend mjwarp`). Not in the submission results.
- Physical Unitree G1 on site: only with an organizer present, e-stop in reach, and Adnan's go-ahead; stand-still or slow walk only.
- Domain Randomizer lighting/texture sweeps: only meaningful with a camera-based policy (ours read joint state).
- ML-Agents harness (`hbench/adapters/unity.py`, `unity/Assets/HBench`): built before we knew Kinema is the path; mark legacy after the event.

## Done (details in docs/WORKLOG.md)
- hbench core: run / verify / compare / report / explain / power / leaderboard; Wilson CIs, paired McNemar, difficulty curves, latency section, `--workers`.
- Adapters: `g1_walk` (400/400 reproduced, curb edge 3.8–5.5 cm, paired p = 0.004), `mujoco_g1` (160/160), `kinema` (tutorial: PPO 50/50 vs weak 6/50, 100/100), `process`, `mock`, `unity` (compile-checked only).
- Results site (private), `scripts/demo.sh` (13 s), AGENTS.md / CLAUDE.md / HANDOFF.md / WORKLOG.md.
