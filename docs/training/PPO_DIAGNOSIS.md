# Cup handover PPO investigation — 2026-12-13

## Outcome

**Partial result: PPO demonstrably learns reaching, but no successful learned pickup/hold has been obtained in these short CPU experiments.** Do not present this as a solved handover policy. The requested alternative evidence of a rising return curve is available; the larger goal remains open.

Created `nist_arena/cup_handover_g1_learn/task.yaml` and a byte-identical copy of the original `props.xml`. Stock Kinema loads and trains this variant without vendor modifications. All changes are left in the working tree; no commit or push was performed.

## Exact diagnosis from this checkout

Sources: `third_party/kinema/kinema-modules/02_task_definition/python/src/taskdef/tasks/declarative/task.py` (setup/reset, action_to_ctrl, compute, update_latches), `declarative/expr.py`, `04_rl_algorithms/python/src/rlkit/{ppo,models,signals,demos,cli}.py`, and `examples/kinema_shim/g1_can_controller.py`.

1. **Reward units differ by 50× at dt=0.02.** `compute()` multiplies expression, success, action-rate and joint-velocity terms by control_dt. Potential terms instead pay `weight * (gamma * phi(next) - phi(previous))` without dt. The goal potential has weight 20 and gamma .98: even a stationary cup pays `-0.4 * phi` every control step. In the original final deterministic evaluation, mean episode goal-potential contribution is **−66.856**, while the two reach contributions together are **+0.187**. The original `success: 10` pays only **0.2 once**, since successful episodes terminate immediately.

   Nuance: a negative potential increment is not intrinsically incorrect. With matching discount and correct terminal handling, discounted potential shaping telescopes and can preserve the optimum. Here the implementation uses the physical final phi at termination instead of zero, leaving a `gamma^T * phi(final)` boundary term. Short failed episodes can therefore change the shaping objective. Large undiscounted negative returns alone do not prove a PPO bug; their scale relative to useful signal, finite-horizon handling and sparse exploration are the concern. The new task removes these potential terms rather than mismatching their discount.

2. **The reach point is not the collision point.** Original reach/relative observations use wrist-local `@0.1,0,0`; the working controller uses `@0.02,0,0`, the centre of the colliding wrist box. The original point is 8 cm beyond it. Both original reach rewards attract these points toward the same cup origin, rather than guiding the colliding surfaces to opposite sides. `1-tanh(8*d)` also gives little signal far from the cup.

3. **Exploration must coordinate 14 joints, clearance, contact and friction.** The script raises above the table, moves forward while wide, lowers beside the cup, squeezes, waits for bilateral contact, then lifts. Independent joint noise does not encode that sequence. Original contact reward is only the product, so a single useful touch earns nothing. Observations did not include contacts. Smoothness and joint-velocity costs provide an easier optimization signal than rare coordinated grasps.

4. **Scale 0.8 is radians per action unit, not an incremental motion bound.** `ctrl = stand_ctrl + 0.8 * action`; DeclarativeTask does not clip actions. PPO samples an unbounded Gaussian. Default initial std 1 produces 0.8-rad target noise before actuator constraints, independently each 20 ms. Lowering the task scale alone would also rescale all useful commands. I kept the action interface and scale unchanged and tested smaller initial std separately. Reset noise is uniform ±0.05 rad on the 14 action joints only, not all robot joints; this is much smaller than default exploration. It was preserved for comparison.

5. **Temporal credit is short.** Default PPO gamma .98 gives a nominal 50-step / 1-second horizon; rollout 24 spans .48 s; GAE additionally uses lambda .95. The scripted motion takes several stages. The task already allows 400 steps / 8 seconds, so simply lengthening episodes is not the primary fix. A second controlled experiment uses gamma .995, rollout 64 and std .2. Both tasks receive the same settings within each comparison.

6. **Success is demanding but achievable, not apparently broken.** It requires `give < 0.04 and touch_l and touch_r`, for **10 consecutive** steps (0.2 s). Any interruption resets the counter. Contact quantities test matching geom pairs on fresh state; they do not test a minimum clamping force. Success is latched for episode metrics before auto-reset. A local clean reference-controller collection passed **29/32** seeded episodes with this exact predicate, without changing physics. These are fresh seeds, not a reproduction of the user's reported 49/50. The condition has no explicit uprightness, release or human receiver requirement, and remains unchanged.

7. **No stock residual controller option.** Declarative action kinds are position_offset, motor and eef_delta; the latter describes one end effector, not a two-wrist residual policy. Residual learning would require a custom task/controller with explicit phase/command state, a batched GPU-compatible implementation, and evaluation of the combined controller. Calling that a standalone learned policy would be misleading. rlkit has a BC auxiliary-loss implementation, but its demonstration reader raises NotImplementedError. A self-contained exploratory neural warm-start experiment was tried without modifying vendor files; see below. No scripted policy is silently added to PPO actions.

8. **The exact H200 failure is not reproduced here.** These CPU runs do not reproduce the reported −1.57 plateau or std .24, and no GPU logs/checkpoint were supplied. The conclusions above are supported local mechanisms, not proof of one unique cause of that remote run. This checkout's CLI requires `--run-name`; its default rollout=24 would yield 58,982,400 steps for 4096×600, not ~43M. The pasted command/config may be abbreviated or from a different Kinema version. Archive actual args.json/ppo.json/train_log.jsonl and inspect `nan_resets`, episode length and per-term logs on the VM before attributing the remote result solely to shaping.

## Variant changes

- Physics, action actuator order/scale/key, reset, spawn distribution, handover goal, control dt, 8-second horizon, drop termination and success dependencies/predicate are unchanged.
- Wrist collision centres target cup-local `[.015, +/-.06, .04]` offsets. Cup-local targets rotate with the mug; this is a shaping choice, not a success change.
- Broad per-wrist `2*exp(-3*reach)` rewards plus `2*exp(-12*max(reach_l,reach_r))` reward progress by the worse arm.
- Individual contact weight 1, bilateral contact weight 4.
- Bilateral-gated normalized lift weight 8, bilateral-gated `exp(-10*give)` weight 12. Lift normalization uses the unchanged initial height .781 and goal height .90; clipped to [0,1].
- Success weight 2500 becomes a terminal reward of 50. Action-rate penalty .05→.005, joint-velocity penalty .0005→.00005; base-height penalty unchanged.
- Corrected wrist relative-observation reference points and appended two contact observations (54→56 state dimensions). Original checkpoints are therefore **not** drop-in policies for this variant.
- This is simultaneous state-dependent staged shaping, **not** an implemented scheduled reset curriculum. DeclarativeTask has no configurable per-joint reset pose or tunable curriculum parameters in this checkout; moving wrists near the mug would require changing the task/model or a custom reset wrapper. Neither was silently done.
- All shaping values remain provisional hbench choices, not NIST thresholds. Metadata is documented in the variant README because Kinema rejects arbitrary top-level task YAML keys.

## Matched short CPU experiment A

Both: seed 1, 32 environments, 4 physics threads, CPU, 120 iterations ×24 rollout = **92,160 steps**, hidden [128,128], lr_max .0003; remaining PPO settings stock (gamma .98, init_std 1, scalar std). The only task differences are listed above. The different observation width means initial weights are not numerically identical networks.

Deterministic evaluation uses a fixed independent vector reset seed **1000**, 16 environments, one episode per environment; excludes auto-reset episodes. Each row is computed from its `trials.jsonl`, not a selected training-log episode. Returns use each task's own reward and are **not directly comparable between tasks**. Compare within-task changes, distances, and the unchanged success test.

| Iteration | Original return | Learn return | Original success | Learn success | Learn mean L/R reach (m) |
|---:|---:|---:|---:|---:|---:|
| 0 | -90.3983 | -8.2530 | 0/16 | 0/16 | .3992 / .3980 |
| 40 | -69.8042 | 17.2070 | 0/16 | 0/16 | .2287 / .2248 |
| 80 | -69.9910 | 21.5831 | 0/16 | 0/16 | .1394 / .1830 |
| 120 | -67.2947 | 23.4136 | 0/16 | 0/16 | .1028 / .1508 |

The last three learn checkpoints show rising return even after early base stability improves. The final mean episode length falls from 400 at iterations 40/80 to 371.25 at 120, so the return increase is not just surviving longer. **No bilateral contact steps at any of these checkpoints.** Thus this is evidence of learned reach/stability, not learned grasp. Original final goal distance stays near its initial value; neither task solves handover in this budget. These are one-training-seed results, not a multi-seed significance claim.

Training wall times from train_summary.json: original **70.5 s**, learn **79.6 s**. The runs overlapped on this machine, so this is not a throughput benchmark.

Artifacts under `.codex-logs/policy_runs/`: `original_cpu`, `learn_cpu` (raw args/config/PPO config/logs/checkpoints); evaluation folders `original_initial`, `original_40`, `original_80`, `original_final`, and the analogous `learn_*` folders.

## Matched CPU experiment B: longer horizon and less noise

Both: seed 1, 32 envs, 120 iterations, rollout 64, gamma .995, init_std .2, std_type log, hidden [128,128], lr_max .0003, otherwise stock. **245,760 transitions per task.** Same fixed-seed 16-episode deterministic evaluation as experiment A.

| Task | Final return | Success | Mean L/R reach (m) | Bilateral steps | Training time |
|---|---:|---:|---:|---:|---:|
| Original | -70.0099 | 0/16 | .4218 / .3457 | 0 | 170.2 s |
| Learn | 15.9081 | 0/16 | .1938 / .2958 | 0 | 212.5 s |

This did not beat experiment A's learn-task final return or reaching distance despite more transitions. Both adaptive learning rates reached 1e-5 by iteration 10. It does not isolate gamma from exploration or rollout effects: all three changed together as a training recipe. I therefore do not recommend it over A on this evidence. Exact args/configs are in `original_longhorizon` and `learn_longhorizon`; evaluation records in their `_eval` directories.

Reproduce B by using the A train command with unique run names and adding `--ppo gamma=0.995 --ppo rollout=64 --ppo init_std=0.2 --ppo 'std_type="log"'`.

## Exploratory demonstrations (not PPO success)

The diagnostic script collected reference-controller state/action pairs: `expert` (32 episodes, action perturbation std .02, seed 1) and `expert_clean` (32 episodes, no perturbation, seed 2). Only successful trajectories entered these two demonstration sets (12 and 29 episodes respectively). Supervised actor fits used the same neural architecture and ordinary rlkit checkpoints.

The noisy-demo-only actor (`bc_eval`) and combined-data actor (`dagger1`, seed 3) both failed all 16 rollout episodes despite small training MSE. The first stalled around the initial pose; this illustrates rollout distribution shift/accumulating action error. One shadow-teacher data-aggregation attempt (`bc_dagger1_eval`) also failed all 16 and was worse, so I did not recommend it or label it PPO. Its greater cup height is not evidence of a controlled lift: bilateral contact averaged only .1875 steps. A separate agent has claimed BC work as task B7; its files were not edited. These optional diagnostic branches remain reproducible in the helper, but are not needed for the declarative variant or GPU command.

## Reproduce experiment A

From the repository root:

```bash
export SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
KINEMA_PY=third_party/kinema/kinema-modules/.venv-kinema/bin/python
for variant in original learn; do
  task=nist_arena/cup_handover_g1/task.yaml
  if [ "$variant" = learn ]; then task=nist_arena/cup_handover_g1_learn/task.yaml; fi
  "$KINEMA_PY" -m rlkit train --task-spec "$task" \
    --backend mujoco_cpu --device cpu --envs 32 --threads 4 --iters 120 --seed 1 \
    --run-name "${variant}_reproduce" --runs-dir .codex-logs/policy_runs \
    --ppo 'hidden=[128,128]' --ppo lr_max=0.0003 --ppo log_every=10 --ppo keep_every=40
  "$KINEMA_PY" scripts/cup_policy_experiment.py rollout \
    --run ".codex-logs/policy_runs/${variant}_reproduce" --envs 16 --seed 1000 \
    --out ".codex-logs/policy_runs/${variant}_reproduce_eval"
done
```

To evaluate intermediate checkpoints, append `--ckpt it_00040.pt` or `it_00080.pt` and use a distinct output folder. To evaluate the initial actor, omit `--run` and supply `--spec`; the helper recreates seed-1 [128,128] initialization. `summarize --out EVAL_DIR` reads the diagnostic trials file. Training logs and evaluations are distinct; the helper's trials schema is not hbench's benchmark schema.

## Validation / working tree

- Attempted `git pull --rebase` before changes; it refused because of existing unstaged user/other-agent changes. I did not stash, commit, reset or overwrite them.
- Required `.venv/bin/python -m pytest -q` failed during collection on three downloaded Unitree SDK examples (missing unitree_sdk2py), before this change.
- Before and after `.venv/bin/python -m pytest tests -q`: 110 passed, 1 skipped (three pre-existing torch deprecation warnings). `python3 -m py_compile scripts/cup_policy_experiment.py` and `git diff --check` also passed.
- Byte identity and equality of physics/reset/action/success-related spec fields checked; see `.codex-logs/policy_validation.json`.
- The actual DeclarativeTask compute path was exercised with synthetic measured quantities to verify no success without bilateral contact, no success at nine steps, counter reset on a lost contact, success at ten consecutive steps, and exactly 50 terminal reward. This unit-level predicate check is not a physical success trial.
- No curated run is committed, so no hbench verify badge is claimed. Raw CPU PPO/evaluation artifacts live in `.codex-logs`, not benchmark examples.

## Exact GPU command (next experiment, not a demonstrated handover solution)

Use the best demonstrated *reaching* configuration from experiment A first, so the GPU run tests more samples rather than simultaneously changing the reward, optimizer and exploration. It retains gamma .98; the longer-horizon / lower-noise alternative is separately measured below and is not assumed better. No BC dataset or script controller is needed.

From the VM repository root, after copying the new variant directory:

```bash
export SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd third_party/kinema/kinema-modules
.venv-kinema/bin/python -m rlkit train \
  --task-spec ../../../nist_arena/cup_handover_g1_learn/task.yaml \
  --backend mjwarp --device cuda --envs 4096 --iters 600 --seed 1 \
  --run-name cup_handover_g1_learn_ppo_s1 --runs-dir runs \
  --ppo 'hidden=[128,128]' --ppo lr_max=0.0003 \
  --ppo gamma=0.98 --ppo rollout=24 --ppo init_std=1.0 \
  --ppo log_every=10 --ppo keep_every=50
```

This schedules 58,982,400 transitions with this checkout. Preserve the run directory, task/props checksums and package versions. Examine contacts (`expr_3`, `expr_4`), lift (`expr_5`), carry (`expr_6`), terminal reward (`success_7`), `nan_resets`, episode lengths and actual success, not just return. If only reach rises, do not call it solved or blindly add iterations; use the separately developed demonstration curriculum/initialization, or a properly exposed two-wrist controller action space.

For a deterministic physical rollout check on the VM (or after copying the run back and updating its absolute spec path), from the repo root:

```bash
third_party/kinema/kinema-modules/.venv-kinema/bin/python \
  scripts/cup_policy_experiment.py rollout \
  --run third_party/kinema/kinema-modules/runs/cup_handover_g1_learn_ppo_s1 \
  --envs 32 --seed 1000 --out .codex-logs/policy_runs/gpu_policy_cpu_eval
```

The evaluator intentionally uses CPU MuJoCo even for a CUDA-trained network; measure GPU-backend evaluation separately with `python -m rlkit eval --run runs/cup_handover_g1_learn_ppo_s1 --backend mjwarp --device cuda --envs 64 --seed 1000` from the Kinema directory. Neither GPU training nor cross-backend agreement has been tested locally.

Machine/package provenance: `.codex-logs/policy_environment.json`. All tabulated deterministic evaluation aggregates can be recomputed from the per-episode records; `.codex-logs/policy_summary.json` consolidates them. My tracked-file edits are the B6 entry in TASKS.md, the cup-PPO HANDOFF/WORKLOG entries, the new task directory, `scripts/cup_policy_experiment.py`, and `docs/plans/2026-12-13-cup-ppo.md`; other working-tree changes belong to concurrent work and were preserved.
