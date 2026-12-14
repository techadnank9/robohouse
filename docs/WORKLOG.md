# Work log (newest first)

All times PST, Sunday Dec 13 2026. Add an entry at the top whenever you push: what changed, how it was verified, what is open.

## 19:00 GPU runs stopped, results archived (Lane C)
- Nebius H200 VM shut down after saving logs/checkpoints to `docs/training/gpu_runs/`. PPO fine-tune of the behaviour-cloned can policy (`can_bc_ft_gpu`): 62.6% training-rollout success at it 220 (not a held-out eval). PPO from scratch on v2 rewards: rising return, 0% success at it 580.
- Unity: handover scene plays in the Editor (`unity_real_scene/HBenchTrajPlayer.cs`, menu HBench > Make Handover Scene Playable); screen recording `docs/media/videos/unity_editor_handover.mp4`; Dex3 handover videos in kitchen/cafe/office.

## 18:35 Lane A (after the freeze): can handover rendered in the Unity scene
- `unity_real_scene/`: the `can_give_g1` episode rendered with a modelled drink can (generic label) and a seated avatar whose arm follows the simulated hand frame by frame. Video, still, label texture, updated builder and exporter.

## 2026-12-13 Codex: natural right-hand Dex3 can handover (uncommitted)
- New `nist_arena/can_hand_g1_dex3/`: real-size 66 × 122 mm can, colliding Dex3 fingers, unchanged torso brace and compliant receiving palm. Right arm pose IK + thumb/index/middle closure, upright chest-height carry, contact-force-gated release and initial retraction; left arm relaxed. No robot-object weld or object pose overrides.
- Full controller **50/50 (Wilson 95% 92.9–100%)**, no-finger-close **0/50 (0–7.1%)**; both **50/50 fully reproduced**, matched seeds, no transport crashes in final runs. Curated evidence `examples/g1_dex3_can_handover/`. Initial over-parallelized runs with transport timeouts archived in `.codex-logs/dex3/interrupted_parallel_runs/`; complete suites rerun with one worker each.
- Inspected MuJoCo grasp/carry/present/release renders; `scripts/unity_live.py dex3` completed a successful live Unity episode. Optional `export_traj.py` Dex3 export: 662 frames with finger meshes and receiver track; no new dressed-room movie. Docs `docs/G1_DEX3_HANDOVER.md`, report `.codex-logs/dex3_report.md`.
- Final project tests: **128 passed, 1 skipped** (`.venv/bin/python -m pytest -q tests`); two successful live Unity episodes; `git diff --check` clean.
- Limits: braced simulation, exact-state script, narrow jitter, inherited high can friction, cooperating cupped-plate receiver. Success ends during initial retraction, not full return to rest. No hardware or learned-policy claim. No commit/push; forbidden BC/learning paths untouched.

## 18:04 Lane A (after the freeze): real-size drink can handed to a moving hand, 50/50 and 50/50 held out
- `nist_arena/can_give_g1/`: 330 ml can (66 x 122 mm, 0.37 kg); a hand (cupped plate on a soft weld to a scripted target) reaches in, takes the can's weight and withdraws 23 cm. Controller mode `give`: shoulder-roll limit (upper arms were jamming on the torso) and wrist-orientation control in the IK.
- Through hbench, 50 trials each, verify 50/50 on all: seed 42 50/50; held-out seed 43 50/50; no wrist levelling 0/50; no shoulder limit 0/50 (paired p = 1.8e-15 each); no raise step 50/50. Runs in `examples/g1_can_give/`. Earlier suites re-run unchanged (46, 49, 37). 112 tests pass.
- Open: hand is a rigid plate on a fixed line, driven by the same script; exact state, +/- 2 cm start jitter; handover height 0.84 m; torso braced.

## 2026-12-13 Codex: can BC/DAgger export (uncommitted)
- Reconstructed interrupted mug v3–v6 findings, collected can expert/noisy/DAgger trajectories, and trained native rlkit actors. Selected v12 after 20/30 development successes; independent exported-policy evaluation: **31/50 (62%)** on seeds 50000–50049. Meets the 50% export milestone; 70% target remains open.
- Selected training uses noisy expert and DAgger states plus anticipatory plateau labels to address unobserved teacher dwell timers. No task/physics/success changes, no expert at evaluation. Report: `.codex-logs/bc_report.md`; checkpoint `.codex-logs/bc/can/export/ckpt/final.pt`; H200 recipe `.codex-logs/bc/can/finetune_h200.sh`.
- Verified export/native init_from exact action equality on 512 states and one native CPU PPO iteration; project tests 112 passed, 1 skipped. Full pytest has the same three pre-existing Unitree SDK import errors. GPU improvement/parity and physical performance remain untested. No commit/push; excluded scene/learn directories untouched.

## 2026-12-13 Codex: dressed red can handover (uncommitted)
- Built on Kaushik's current mug/bottle renderer; added a generic red cola can with white wave and silver rims/lid matching the .045 m radius, .14 m physics cylinder. Successful seed-42 `can_handover_g1` trajectory, controller `full`; no policy/task physics edits.
- Exporter now checks the task success metric, captures the terminal pose before auto-reset, and distinguishes can/bottle/mug. Fresh exports for all three pass pose and success checks.
- Added `unity_real_scene/g1_can_handover_real_scene.mp4` and `still_can.jpg`, updated README rebuild instructions, report `.codex-logs/real_scene_report.md`. Render fixes: material warm-up, receiving pose, cinematic HDR/shadows and can-only light tuning. Assets reused from the external Unity project with 43 manifest checksums verified.
- Unity batch render: 234 frames at 1920x1080; H.264 playback 25 fps, 9.36 s. Inspected opening, pickup, lift, hold and close-up frames. Project tests before/after: 112 passed, 1 skipped; repo-wide collection retains three pre-existing Unitree SDK import failures. Pull/rebase blocked by existing unstaged changes.
- Limits: static render-only person, torso brace, wrist clamp only, no release. User requested no commit/push; excluded BC/learning files untouched.

## 17:47 Lane A (after the freeze): bottle handed to an open palm, 37/50
- `nist_arena/bottle_handover_g1/`: the G1 carries a bottle to a fixed open palm (a plate standing in for a hand), sets it down and lets go. Controller mode `to_palm`. `suites/g1_bottle_handover.yaml`, run in `examples/g1_bottle_handover/`: 37/50, 13 timeouts, verify 50/50. Can and mug re-run: 46/50 and 49/50. 102 tests pass.
- `unity_real_scene/`: the same episode rendered with a seated avatar whose hand is under the palm position.
- Open: the palm is rigid and fixed, no person in the physics; failures (bottle slips during the lift) not fixed.

## 17:37 Lane A (after the freeze): dressed Unity scene for the mug handover
- `unity_real_scene/`: one successful mug handover played back in a furnished Unity room with a person (Poly Haven CC0 furniture and lighting, Microsoft Rocketbox avatar, MIT). Video, still, builder script and motion exporter. Render only: the person is static, nothing is released, furniture has no physics. Assets not committed.

## 2026-12-13 Codex: cup PPO diagnosis and dense-reward experiment (uncommitted)
- Added `nist_arena/cup_handover_g1_learn/` with byte-identical props and unchanged success/reset/action contract; corrected wrist reach geometry, staged contact-gated rewards and dt-aware terminal bonus. No Kinema vendor changes.
- Matched 92,160-step CPU PPO runs: fixed-seed learn-task return -8.253 -> 17.207 -> 21.583 -> 23.414 at iterations 0/40/80/120; mean wrist reach .399/.398 m -> .103/.151 m. Original and variant both 0/16 successes; no learned pickup claim. Raw diagnostic trials/checkpoints and exact GPU command are linked in `.codex-logs/policy_report.md`.
- Lower-noise/longer-horizon matched runs and unsuccessful neural imitation probes also recorded in the report. These are experiments, not benchmark submissions. B7's separate BC implementation was not changed.
- Verified identical props and success dependencies, consecutive-contact hold semantics and terminal reward. Project tests: 110 passed, 1 skipped before and after; repo-wide pytest collection fails on three pre-existing downloaded Unitree SDK examples. `git diff --check` passes. Pull/rebase blocked by existing unstaged changes; user explicitly requested no commit/push.
- Open: reliable learned bilateral clamp, lift and hold, multi-seed training validation and GPU/CPU physics parity.

## 17:10 Lane A: one-hand mug pick-up, first version, 22/50
- `nist_arena/cup_onehand_g1/`: mug with an overhead hook handle; the G1's right wrist slides under the bar and lifts (no fingers on this model, so a hook, not a grasp). Controller mode `one_hand`. `suites/g1_cup_onehand.yaml`, run in `examples/g1_cup_onehand/`: 22/50, verify 50/50. Two-arm mug re-run after the controller change: still 49/50. 100 tests pass.
- Open: 28/50 failures not diagnosed; no baseline run.

## 17:00 Lane A: G1 mug handover (hollow mug with handle), 49/50 through hbench
- `nist_arena/cup_handover_g1/`: the can replaced by a hollow blue mug (16 wall segments, base, handle), same outer size and mass. Same scripted controller. Suites `suites/g1_cup_handover*.yaml`, runs in `examples/g1_cup_handover/`: 49/50, no raise 0/50, verify 50/50 each, paired p = 3.6e-15. 98 tests pass.
- A shorter mug (10-12 cm) got 15/50: the wrists passed over it at nearer start positions. Size then set to the can's, so 49/50 is tuned on these seeds.
- `scripts/g1_cup_handover_live.py`: live MuJoCo viewer window of the handover.
- Open: handle not used, no person or release, torso braced, scripted not learned.

## 16:40 Lane A: G1 can handover now runs through hbench (46/50, verified)
- The Kinema shim and adapter take a scripted controller: `--adapter-arg script=g1_can_handover --adapter-arg script_mode=full|firm_squeeze|no_raise` (controller in `examples/kinema_shim/g1_can_controller.py`). Policies and existing suites are unaffected; 94 tests pass.
- Suites `suites/g1_can_handover*.yaml`, runs in `examples/g1_can_handover/`: default 46/50, firm squeeze 42/50, no raise 0/50; verify 50/50 reproduced on each; default vs no raise paired McNemar p = 2.8e-14, default vs firm p = 0.39.
- Open: scripted, not learned; no person, no release; torso braced.

## 16:25 Lane B: latency before/after on a Unitree G1 policy; can pick-up still 0%
- Trained `runs/v5_drawer_g1_strong` on Jason's Mac (`nist_arena/drawer_g1`, 500 iterations, seed 1, 418.8 s; 64/64 in `rlkit eval`), exported to ONNX, ran `scripts/latency.py`.
- PyTorch eager 0.0452 ms mean / 0.1226 ms p99 vs ONNX Runtime 0.0070 ms / 0.0137 ms (6.5x mean, 9.0x p99), 10,000 calls each; max action difference 2.4e-06. G1 physics step 2.70 ms, so the control loop goes 364 to 370 Hz (+1.4%); required 50 Hz. New section in `docs/LATENCY.md`, raw data `docs/latency_drawer_g1.json`.
- Can pick-up (`nist_arena_standin/can_pickup_g1`): round 1 learned to swat the can off the table (early termination rewarded it); fixed in `task.yaml`; round 2 still 0% success at iteration 380 of 500. Details in that folder's README. Nebius was not used (Jason's account has no access to the project).
- Open: README and site latency numbers are still the tutorial ones (C5).

## 16:25 Lane A: Unitree G1 picks up a can and holds it at a handover point (scripted): 47/50, 45/50
- `nist_arena/can_handover_g1/` + `scripts/g1_scripted_handover.py`: braced G1 clamps the can between its wrists, lifts it and holds it at the handover marker. Scripted waypoints + IK, no learning. 50 seeded episodes: 47/50 (seed 42), 45/50 (seed 43); firm squeeze 43 and 40; without the raise step 1/50. Details and limits in the folder's README.
- Why the Lane B version could not work as laid out: at x = 0.30 m the wrists cannot close around the can, and the 20 cm front brace blocks the elbows. This copy moves the can 10 cm closer and narrows the front brace to 8 cm. **Lane B: retraining PPO on this layout may now succeed.**
- Not through hbench (scripted controller), so no verify badge. No person, no release, wrist clamp not a hand grasp.

## 16:15 Lane A: scripted pick-and-place on the Panda gripper task; G1 can handover still 0%
- `scripts/scripted_pick_place.py` + `examples/pick_place_scripted/`: hand-written waypoint controller on Kinema's built-in `pickplace` task (Panda, block to a raised stand, stand-in for handing an item over). 50 seeded episodes: 39/50 (seed 42), 31/50 (seed 43), repeat identical; weaker variants 17/50 (full squeeze) and 12/50 (no align). No learning; not through hbench.
- `nist_arena_standin/can_handover_g1`: trained 2 more seeds on Kaushik's Mac (600 iterations, CPU): 0% both. Checked that both wrists can geometrically reach the can at the table, lifted and handover points, so it is a training problem, not an impossible layout.
- Nebius CLI installed on Kaushik's Mac; the project login has not been done yet, so no GPU was used.
- Open: pick-and-place is not a cup, not the G1, has no person and no release test.

## 16:05 Lane A: Unity render-server video and Domain Randomizer dataset
- Render server (Kinema module 6): built the render player and rendered an 8 s, 1280x720 URP video of the G1 opening the drawer (400 frames, 18 episodes). Recipe and a macOS gotcha in `docs/UNITY_RENDER_AND_DR.md`.
- Domain Randomizer: `unity/Assets/HBenchArena/Editor/StandinDrDataset.cs` builds a scenario on the drawer station (drawer opening, light, camera); a headless run wrote 40 labelled frames (carcass, drawer_front, pull_bar; 120 instances), exit code 0. Text outputs in `examples/dr_drawer_dataset/`.
- Not committed: the video and the images (pending an OK from Ultimate Bots on publishing renders). They are on Kaushik's Mac.
- Open: dataset is not used by any policy (ours are state-based); colour randomization had no visible effect; video camera angle hides the hand.

## 15:55 Lane B: experimental G1 can pick-up and handover tasks (no passing policy yet)
- `nist_arena_standin/can_pickup_g1` and `can_handover_g1`: hand-written MJCF + task.yaml (not Unity exports). Braced G1, both arms, clamp a can between the wrists and lift it 8 cm / hold it at a handover point. Thresholds ours, provisional. Details and train command in `can_pickup_g1/README.md`.
- Verified: both compile (`taskdef inspect`); a 3-iteration training run completes. Not verified: that success is reachable; not run through `check_arena_export.py` or hbench.
- 8 seeds of the pick-up task training on Jason's Mac (CPU), 0% success at iteration 170 of 600. MuJoCo Warp needs CUDA, which this Mac lacks; anyone with a Nebius GPU box can train with `--backend mjwarp --device cuda --envs 4096`.

## 17:00 Unity pipeline reproduced on this Mac (Lane C, no dependency on Lane A's machine)
- Unity 6000.7.0f1 reinstalled here (after clearing caches), project from `scripts/setup_unity_project.sh` compiles with 0 errors (Kinema scene-to-MJCF, render-server, policy-runtime packages + HBench arena builder).
- `scripts/unity_build_export.sh`: builds the stand-in scenes and exports drawer, lever_latch, drawer_g1, lever_latch_g1 through Kinema's exporter headless. All four match the committed `nist_arena/` exports exactly (task.yaml and props.xml, ignoring comment headers) and pass `check_arena_export.py`.
- GPU can-handover training: iteration 110/400, 0% success so far.

## 16:55 Combined Kaushik's G1 can handover + Nebius into submission (Lane C)
- Recount: 2,045/2,045 verified real-physics trials, 0 crashes (adds Kaushik's 150 can-handover trials and the g1_real/g1_handover dry runs). SUBMISSION + DEMO updated with the can handover (46/50, p = 2.8e-14 vs no raise) and Nebius results.
- GPU training switched to Kaushik's fixed layout `nist_arena/can_handover_g1` (original can_pickup layout is geometrically unreachable per his note): MuJoCo Warp, 4,096 envs, 400 iterations, run `can_handover_g1_gpu` on the H200.

## 17:00 Lane ownership + GPU training (Lane C)
- Lane B (policies, latency, can tasks) owner changed to Adnan + agents; commits authored as "Jason Chen" were made from this team's setup.
- `hbench-repro` H200 restarted; G1 can pick-up training on GPU (MuJoCo Warp, 4,096 envs, 600 iterations, ~38k env steps/s vs ~8k on the Mac CPU). 0% success at iteration 60.
- Unity 6000.7.0f1 reinstalling via Hub GUI after clearing caches (20 GB free).

## 16:50 Nebius H200: cross-machine reproducibility + GPU throughput (Lane C)
- Cross-machine (Mac arm64 -> Linux x86 Xeon): 568/595 trials bit-exact, 595/595 identical outcomes; drift only in final-state hashes of chaotic tasks. Details `docs/nebius/README.md`.
- Kinema GPU physics (MuJoCo Warp, H200) on the Unity drawer task: 126,502 env steps/s at 4,096 envs vs best CPU 10,276 (12.3x); GPU slower than CPU for 1 env.
- VM stopped. verify's cross-machine note no longer says 'Unity physics'.

## 16:15 Drink hand-over for the physical G1 (Lane C)
- `hbench/handover_plan.py`: IK on the G1-with-hands model (pelvis fixed): pre-grasp, grasp, lift, hand-over, retract; all within 1 mm, no arm-to-body contact.
- `hbench/adapters/g1_handover.py`: plays the waypoints at <= 0.5 rad/s (smoothstep). Real robot: right arm only via `rt/arm_sdk` with weight blend (Unitree's arm example gains kp 60/kd 1.5); legs stay with the stock controller. Optional Dex3 grip (`rt/dex3/right/cmd`, provisional close angles). Gates: GO, A to start, hold still until A (person has it), B abort with slow retract (not interruptible by a held B), SELECT releases arm_sdk, 20 s hold timeout; operator scores X/Y.
- MuJoCo preview: `suites/g1_handover.yaml` 5/5, 5/5 reproduced; `tests/test_g1_handover.py` 5 tests; preview video `docs/media/g1_handover_preview.mp4`. Runbook `docs/G1_HANDOVER.md`. Not yet run on hardware.
- Unity Editor 6000.7.0f1 downloading on this Mac (Hub CLI); user signs in to Hub for the license when done.

## 16:05 Combined Jason's can tasks + Kaushik's README (Lane C)
- Jason's `can_pickup_g1` / `can_handover_g1` load and compile in the export checker; their compound success predicates are not auto-checkable; no passing policy yet, so they stay out of the results (parked in TASKS.md).
- Kaushik's README section merges cleanly with the `g1_real` row. 91 tests pass.

## 16:00 Physical G1 path (Lane C): `g1_real` adapter + runbook
- Submission requirement: run on the physical Unitree G1. Only Unitree's pretrained walking policy is meant for the real robot (our G1 manipulation tasks rely on a torso brace and unrealistic wrist speeds).
- `hbench/adapters/g1_real.py`: Unitree's deploy_real control logic (same obs, gains, arm hold, 29-motor `hg` layout, init matches their `init_cmd_hg`) wrapped in hbench trials. Gates: START to stand (hoisted), A per trial, B/stick abort, SELECT damping, auto-damping above 40 deg tilt with session halt, vx <= 0.5 m/s, <= 10 s per trial, `allow_motion=true` + typed GO required for hardware.
- MuJoCo backend runs the identical code (with an emulated hoist): `suites/g1_real.yaml` dry run 15/15, reproduced. `tests/test_g1_real.py`: 4 safety tests pass. `verify` refuses physical runs (not re-executable) and points to sim-vs-real `compare`.
- `unitree_sdk2py` needs cyclonedds 0.10.2 = Python 3.10: `.venv-g1real` on this Mac has SDK + torch + MuJoCo + hbench.
- Runbook: `docs/G1_REAL.md`. Not yet run on hardware.

## 15:50 Lane A: G1 drawer policy + Unity viewer recipe
- `policies/standin_drawer_g1/`: the trained G1 drawer policy as ONNX (50/50 in hbench), its layout file, a viewer camera, and the steps to build Kinema's standalone viewer app for it.
- Built and ran the viewer on macOS (Unity 6000.7.0f1): G1 opens the drawer in a Unity window, 6/6 episodes in a 3 s test. The app itself is not committed: it embeds Kinema (pre-release, team only).
- Open: no video recorded yet; lever and Panda viewers not built.

## 15:15 Lane B: latency before/after on the Unity drawer policy (version 2 export)
- Trained `runs/unity_drawer_strong` on Jason's Mac from `nist_arena/drawer/task.yaml` (300 iterations, 64 envs, 119.6 s; 64/64 in `rlkit eval`), exported to ONNX, ran `scripts/latency.py`.
- PyTorch eager 0.0473 ms mean / 0.1515 ms p99 vs ONNX Runtime 0.0073 ms / 0.0290 ms (6.5x mean, 5.2x p99), 10,000 calls each; max action difference 3.3e-06. Control loop 938 to 974 Hz (+3.9%); required 50 Hz. Added as a section in `docs/LATENCY.md`, raw data in `docs/latency_drawer.json`.
- Measured with other apps open (load average about 6): absolute times run higher than the 14:05 tutorial table; a second pass gave 6.5x again. A first pass taken while a MuJoCo viewer was running was discarded.
- Also added two live viewers: `scripts/play_policy.py` (any Kinema run) and `scripts/play_g1_walk.py` (g1_walk adapter; first six curb trials match the committed run seed for seed).
- Open: README and site still quote the tutorial numbers (C5); latency not measured on the G1 drawer policy.

## 15:40 Combined Kaushik's v2 + G1 exports and Jason's drawer latency (Lane C)
- **Withdrew** the 14:25 Panda drawer results (v1 exploit: drawer opened without the bar, found in Kaushik's review). `examples/kinema_nist_unity/` now holds v2 runs.
- Retrained locally with Kaushik's settings (policies in gitignored `runs/v2_*`, `runs/v5_*`). Panda v2: drawer 50/50 vs 0/50 (25 it., paired p = 2e-15), lever 50/50 vs 46/50 (p = 0.13). Matches Kaushik's independent numbers (50/0, lever 46).
- G1 (braced, right arm), `examples/kinema_nist_g1/`: strong 500 it. vs 100 it.: drawer 50/50 vs 38/50 (p = 5e-4), lever 50/50 vs 0/50 (p = 2e-15). Kaushik's 4-level suite (`nist_arena/hbench_suite_g1.yaml`): drawer 50/39/0/0, lever 50/0/0/0. His 100-iteration lever policy scored 10/50, ours 0/50: undertrained policies differ across training runs; strong policies match.
- Shim: per-process scene cache now links a shared `menagerie/` (fetched robots), so G1 works with `--workers` (fetch once: command in nist_arena/README.md).
- README, SUBMISSION, DEMO talk track, demo.sh (adds G1 paired table) and site builder updated; Jason's 6.5x drawer latency added to README.

## 15:05 Lane A: Unitree G1 variants of drawer + lever latch
- `nist_arena/drawer_g1` and `nist_arena/lever_latch_g1`: `robot: g1`, right arm only, torso held by a static front/back brace (no balance controller; unbraced it tips over and nothing trained in three attempts). Exported from Unity by the same builder. Stand-ins, provisional thresholds.
- Verified, 50 seeded trials each (`nist_arena/hbench_suite_g1.yaml`): PPO 500/100/25 iterations and zero action = drawer 50/41/0/0, lever 50/10/0/0 of 50; 400/400 reproduced; both pass the two Kinema self-checks and `check_arena_export.py`.
- Gotcha: fetch the G1 model into the shim's cache first (command in `nist_arena/README.md`), otherwise every trial is a `crash`.
- Open: this is braced arm manipulation, not loco-manipulation; wrist speed is unrealistic (> 5 m/s); official arena still not received; cabinet and door not exported.

## 14:50 Lane A: drawer + lever latch exports, version 2 (retrain needed)
- Review of version 1 found the drawer was opened without the pull bar (fingers wedged behind the front panel). Version 2 shrouds the panel, slows the arm (action scale 0.25) and adds contact and velocity reward terms; success conditions unchanged. Details in `nist_arena/README.md`.
- Verified, 50 seeded trials each through `hbench --adapter kinema`: drawer 300/100/25 iterations and zero action = 50/6/0/0 of 50; lever 50/50/46/0 of 50; 400/400 reproduced. Drawer rollout contacts: hand to pull bar only. Both pass `scripts/check_arena_export.py`.
- **Lane B/C: policies trained on the 14:05 exports no longer match these task files; retrain.** Use the drawer for strong-vs-weak contrast; the lever is still easy.
- Open: Unitree G1 variants of both tasks are being trained now (not pushed yet); official arena still not received.

## 14:40 Submission text, talk track, demo, site (Lane C)
- `docs/SUBMISSION.md`: problem, what we built, results, why it matters, honest limits, reused vs built. Numbers re-derived from verify files: 1,275 / 1,275 real-physics trials reproduced, 0 crashes.
- `docs/DEMO.md`: timed 2-minute talk track matched to `scripts/demo.sh` steps.
- `scripts/demo.sh`: Unity drawer (Kinema) first, then G1 walking + verify, drift caught, paired tables (Unity drawer/lever, G1 curbs), latency table. 25 s.
- Site front page: Unity→Kinema and stand-in table (computed from trials) + latency before/after (from docs/latency_reach.json).

## 14:25 Unity exports benchmarked; parallel Kinema bug fixed (Lane C)
- Kaushik's `nist_arena/{drawer,lever_latch}` (Unity 6000.7 scenes exported with Kinema) pass `scripts/check_arena_export.py`.
- Trained strong (300 it.) + weak (25 it.) PPO for both; Kinema's own `rlkit eval`: drawer strong 100%, weak 17%.
- First hbench run showed strong 3/100: **harness bug**, not the policy. With `--workers 4`, parallel Kinema shims composed the same scene into one shared cache file (one read it half-written), and the process adapter then refused every later trial. Fixes: per-process `SCENE2MJCF_CACHE`; process adapter respawns its bridge after a crash (test updated); `hbench run` and `verify` now warn loudly on crashed trials and a run with crashes is never badged clean (verify had said "3 of 3 reproduced" while skipping 97 crashes).
- Rerun: drawer 50/50 vs 9/50 (paired p = 9e-13), lever latch 50/50 vs 45/50 (p = 0.06). 200/200 reproduced, 0 crashes. Stand-in rerun identical to before (its earlier numbers were valid).
- Jason's latency table (docs/LATENCY.md) folded into README.

## 14:05 Lane A: Unity Editor up, drawer + lever latch exported from Unity (stand-ins)
- A1/A3: Unity 6000.7.0f1 (macOS, Apple M4), URP 17.7.0 project; Kinema exporter added as a `file:` package; Domain Randomizer 0.3.0-exp.1 tarball installed (SHA-256 verified, compiles).
- A4/A5: `nist_arena/drawer` and `nist_arena/lever_latch`, built by `unity/Assets/HBenchArena/Editor/StandinArenaBuilder.cs` and exported with Kinema's batch exporter. **hbench-built stand-ins, not the official arena** (`nist_arena/README.md`). Robot `panda`, success in goal-distance form.
- Verified: `scene2mjcf check` and `taskdef inspect` pass on both; `scripts/check_arena_export.py nist_arena` OK on both; PPO 150 iterations (~20 s) gives 20/20 per task through `hbench --adapter kinema`, zero-action policy 0/20.
- Caveat for Lane B: both tasks are easy. Training success is ~45% after 10 iterations and the trained arm finishes in under 0.5 s of sim time; a 25-iteration weak baseline will likely pass most trials, so use ~10 iterations or fewer, or ask for stiffer props.
- Open: official arena scene not received from Ultimate Bots; cabinet and door not exported; scenes not inspected in the Editor window; A6 (Unity-rendered video) not started.

## 14:05 Lane B: Kinema on Jason's Mac, tutorial policies, latency before/after
- Kinema venv rebuilt on a second machine (Apple M5, py3.12, mujoco 3.16.0) from the README's install order; `scene2mjcf check` and `taskdef inspect` pass on the tutorial task; hbench tests 72 passed, 2 skipped.
- B1: tutorial reach trained again. Strong (150 iterations, 15.9 s): 64/64 in `rlkit eval`. Weak (25 iterations, 2.7 s): 6/64. Run dirs `runs/reach` and `runs/reach_weak` (local, gitignored).
- B3: `scripts/latency.py` + `docs/LATENCY.md` + `docs/latency_reach.json`. PyTorch eager 0.0333 ms mean / 0.0511 ms p99 vs ONNX Runtime 0.0061 ms / 0.0134 ms (5.5x mean), 10,000 calls each, batch 1, one thread; max action difference 1.9e-06. Control loop 1,300 to 1,347 Hz (+3.7%) because physics is 96% of the tick; required 50 Hz.
- Open: B2 on the official arena export (stand-in policies were already trained in Lane C, see 14:00). Unity in-engine ONNX not measured. `suites/kinema_tutorial_weak.yaml` expects `runs/reach_short`; the weak run here is named `runs/reach_weak`.

## 14:00 Stand-in arena benchmarked (C1b)
- PPO per station on CPU (300 iterations, ~55 s each) + a 25-iteration weak baseline. hbench, 50 seeded trials each, `--workers 4`: strong 190/200, weak 52/200; 400/400 reproduced.
- Per station (strong vs weak, paired exact McNemar): cabinet 50/50 vs 2/50, door 49/50 vs 0/50, drawer 41/50 vs 0/50 (all p < 1e-12), lever latch 50/50 vs 50/50.
- First pass had door and lever too easy (weak policy 50/50); hardened door 35 to 60 deg and lever 40 to 55 deg. Door now discriminates; the lever remains a ceiling because it sits under the Panda's home pose. Kept as an honest finding; the official arena replaces this.
- Latency: ~0.1 ms policy + ~1.7 ms physics per control tick (~550 Hz achievable vs 50 Hz required).

## 13:55 NIST arena stand-in + export checker (Lane C, C1/C2)
- `nist_arena_standin/{drawer,lever_latch,cabinet,door}`: MuJoCo props.xml + Kinema task.yaml in the exact Lane A export layout, robot panda, success = handle point within 3 cm of its open position held 10 steps. Labelled NOT the official arena. Generator: `scripts/make_nist_standin.py`.
- `scripts/check_arena_export.py` (run in the Kinema venv): compiles via taskdef, checks robot not touching props at home, success not trivially true, a prop joint value can reach success, handle reach. Caught two real bugs in the stand-in (MJCF hinge ranges are degrees; door intersected the hand). All 4 now pass.
- Next: train strong + weak PPO per station, run the hbench suite.

## 13:45 Tasks split into three lanes
- `TASKS.md` rewritten: Lane A Kaushik (Unity Editor, NIST arena, Kinema exports to `nist_arena/<task>/`), Lane B Jason (strong + weak policies per arena task, latency before/after in `docs/LATENCY.md`), Lane C Adnan + agents (MuJoCo arena stand-in, export validation, suites, verified runs, site, demo, submission). Handoff contract + timeline with 5:15 code freeze.

## 13:35 Pending tasks
- Added `TASKS.md`: P0 NIST arena from Ultimate Bots + Kinema benchmark + Unity Editor, P1 throughput re-measure / demo rehearsal / submission text / share site, P2 CI, camera policy, physical G1, ML-Agents harness fate. Linked from AGENTS.md, CLAUDE.md, README, HANDOFF.

## 13:30 Docs for agents and teammates
- README rewritten top to bottom; added `AGENTS.md` (rules for any agent), `CLAUDE.md` (pointer for Claude Code), this work log.
- Re-ran both G1 walking runs with `--workers 4` and timing: identical outcomes to the earlier serial runs (158/200, 173/200; curbs 19/40 vs 28/40, paired p=0.004). Both 200/200 reproduced.
- Open: NIST arena export from Ultimate Bots for the Kinema adapter.

## 13:24 Unity Kinema integration (Track 3 pipeline)
- Read the organizer Track 3 doc: Unity's Kinema = Unity authors scenes and renders, Python runs MuJoCo; the NIST arena (door, lever latch, cabinets, drawers) exists in Unity. Sponsors OK'd keeping this repo public.
- Kinema unpacked to `third_party/kinema/kinema-modules` (gitignored) with its own venv (py3.12, mujoco 3.16).
- `--adapter kinema` (Codex) via the process protocol; `suites/kinema_tutorial*.yaml`. PPO trained 150 iterations in 23 s on CPU: 50/50; 25 iterations: 6/50. 100/100 reproduced.
- Per-trial latency (policy ms, physics ms, control Hz achievable vs 50 Hz required, real-time factor) on scorecards; `--workers N` parallel runner, identical hashes to serial (9.1 to 15.1 trials/s with 4 workers; 8 workers was slower until worker threads were pinned to 1).
- Manifests now write the home folder as `~`; verify expands it back.

## 13:00 Results site and difficulty curves
- Trials record seeded `conditions` (curb height, ramp angle, push force); scorecards plot success vs each. Found the policy's edge: curbs 100% under 3.8 cm, 0% over 5.5 cm.
- `scripts/build_site.py` builds a results site from trial data; published privately as a Claude artifact.
- Paired exact McNemar added to compare and `hbench power` (both controllers share seeds).

## 12:45 G1 walking with Unitree's pretrained policy
- `g1_walk` adapter: unitree_rl_gym `motion.pt`, run exactly as Unitree's MuJoCo deploy script, on seeded curb, ramp, step field and push terrain. Videos fixed (renderer must follow the per-trial model).
- Leaderboard and power analysis (Codex). One-command demo `scripts/demo.sh` (13 s).

## 12:30 Real physics and hedges
- `mujoco_g1` adapter (G1 standing, push recovery, slopes) with MP4 per trial: hold_stiff 57/80, hold_soft 46/80, 80/80 reproduced.
- `process` adapter (Codex): JSON-lines bridge for ROS / vendor APIs.
- C# compile check without a Unity Editor (`ci/csharp-check`, .NET 8 + Unity 2022.3 reference assemblies): 0 errors; an injected bad API call does fail the build.

## 12:05 Nebius and explain
- Nebius key is an AI Studio inference key (no VMs). `hbench explain` writes a labelled LLM analysis from summary stats only.

## 11:50 Core build (4 parts in parallel: Claude + 3 Codex jobs)
- Part 1 (Claude): runner, mock adapter, manifest, CLI run/report/verify/compare, crash isolation, resume.
- Part 2 (Codex): Wilson / bootstrap stats, self-contained HTML scorecard, compare.
- Part 3 (Codex): Unity ML-Agents adapter + C# harness.
- Part 4 (Codex): NIST-traced suites, README, demo script. NIST page has no thresholds; transcribed its task list from images (`docs/nist_source.md`).
