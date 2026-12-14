# Braced G1 behavioral cloning: can results and mug history

Historical mug work, interrupted. Original `nist_arena/cup_handover_g1/task.yaml` is authoritative; its success predicate and reset/spawn noise are unchanged. No changes to `cup_handover_g1_learn/` or `scripts/cup_policy_experiment.py`. No commits or pushes.

Implementation:
- `scripts/bc_collect.py`: actual pre-action `env.reset`/`env.step` state observations paired with expert actions, success-only episode filtering; optional action noise and DAgger mixtures.
- `scripts/bc_train.py`: native rlkit `ActorCritic` actor (256,128,64 ELU), native RunningNorm, log-standard-deviation -1.5, native `PPOTrainer.save` checkpoint and args.json.
- `scripts/bc_eval.py`: deterministic closed-loop neural inference, disjoint seed range, task success latch (termination alone is not success), per-trial JSONL.
- `scripts/bc_finetune.py`: native PPOTrainer.init_from, optional demonstration MSE auxiliary loss, fixed normalization, fresh optimizer, checkpoint export. Does not modify rlkit.

Native rlkit has both `--resume` (optimizer/counters too) and `--init-from` (weights and normalization). Its packaged demonstration loader raises NotImplementedError; the wrapper supplies a small NPZ anchor using the trainer's existing BC loss hook.

Environment: Kinema venv, `OMP_NUM_THREADS=1`, `SCENE2MJCF_CACHE=$PWD/.codex-logs/tmp/kinema-cache`.

Baseline checks: `git pull --rebase` refused existing unstaged changes; none stashed. `.venv/bin/python -m pytest -q` fails third-party Unitree collection (missing unitree_sdk2py). Repository-only `.venv/bin/python -m pytest -q tests`: 110 passed, 1 skipped.

## Reconstruction of interrupted mug runs (Dec 13)

The original report ended before the findings; recovered from `.codex-logs/codex_bc.log`, saved args, and trial files:
- v1 and v2: each 0/50 closed loop on seeds 10000–10049. Diagnostic v2 seed 10000 produced action errors above 25; the task does not clip actions. Near-constant observation channels amplified distribution shift.
- v3: clean + noisy demos, minimum normalization standard deviation 0.1, 250 epochs at lr 0.0003 with cosine decay. 0/50 on the same seeds. Actions stayed near the expert range, but stalled at the raised-arm pose. The expert has unobserved phase/dwell timers; near-identical observations can have different next actions.
- v4: initialized from v3; added failed-rollout DAgger labels from v2, normalized observation noise 0.01, requested 400 epochs. Log ends at epoch 200; no saved checkpoint or evaluation.
- v5: initialized from v3, clean + noisy data, transition weight 100, requested 300 epochs. Transition detection compared labels against noisy last_action, mistakenly treating noise as progress. Log ends at epoch 150; no saved checkpoint or evaluation.
- v6: corrected transition detection to consecutive expert labels, requested 200 epochs. Log ends at epoch 10; no checkpoint or evaluation. No v4–v6 success claims are supported.

## Can DAgger experiment (Dec 13, completed)

Authoritative task: `nist_arena/can_handover_g1/task.yaml`, unchanged. Teacher: `G1CanHandover(mode="full")`. Native task observations/actions and success latch; no teacher at policy evaluation. All files under `.codex-logs/bc/can/`. Training/selection seeds are separate from final unseen evaluation seeds.

Baseline: pull/rebase refused existing unstaged changes (nothing stashed). Full pytest has three pre-existing Unitree SDK import errors; project tests pass: 112 passed, 1 skipped. No commit/push; excluded scene and learn directories untouched.

### Collection evidence

Counts below are computed from the corresponding `*.trials.jsonl`; mixed-policy collection success is not neural-only success.

| Dataset | Successful episodes | Episodes |
|---|---:|---:|
| clean.trials.jsonl | 54 | 60 |
| dagger1.trials.jsonl | 0 | 60 |
| dagger2.trials.jsonl | 53 | 60 |
| dagger2_pure.trials.jsonl | 0 | 30 |
| dagger3.trials.jsonl | 28 | 60 |
| dagger4.trials.jsonl | 18 | 50 |
| expert.trials.jsonl | 7 | 150 |
| noisy.trials.jsonl | 29 | 60 |

### Development evaluations

Seeds 10000–10009; additional selection seeds 10010–10029 where noted. Never used as training states. These are reused selection seeds, not the final test.

| Policy | First 10 | Additional 20 |
|---|---:|---:|
| v1 | 0/10 | — |
| v2 | 0/10 | — |
| v3 | 3/10 | 6/20 |
| v4 | 3/10 | 7/20 |
| v5 | 2/10 | — |
| v6 | 0/10 | — |
| v7 | 0/10 | — |
| v8 | 2/10 | — |
| v9 | 0/10 | — |
| v10 | 4/10 | 9/20 |
| v11 | 2/10 | — |

### Selected policy and final unseen evaluation

**31/50 (62%)**, Wilson 95% interval 48.2%–74.1%, seeds 50000–50049. The 50% export milestone is met; the 70% target is not. No additional policy selection used these results. Raw evidence: `.codex-logs/bc/can/final_unseen/trials.jsonl`. Deterministic closed-loop neural actions only: no script, phase, timer, clipping wrapper, or expert intervention during evaluation. Original can task, resets, physics, observations, actions and success predicate unchanged.

Selected **v12** scored 20/30 on development seeds 10000–10029 before the final test. v10 scored 13/30; v3 9/30; v4 10/30. v11 scored 2/10. Final results are simulation results on this Mac/CPU build, not H200 or hardware results and not an hbench full-verify run.

The useful training lineage was:
1. Clean full-mode expert (54/60), plus action noise sigma 0.008 (29/60); keep successful episodes. v2 trained 250 epochs, lr 0.001, transition weight 30, normalized observation noise 0.01, normalization std floor 0.1.
2. DAgger on v2: 60 new seeds 3000–3059, per-step expert probability 0.5, action noise sigma 0.003; teacher observes the learner's actual simulated states each step. Retain failures as well as successes (53/60 mixed-control successes, 12,356 pairs). v4 trained from scratch on clean + noisy + DAgger, 300 epochs, lr 0.001, transition weight 100.
3. Teacher dwell timers are not observed by the MLP. v10 transforms plateau action targets to the next teacher movement plus 3 steps; v12 uses plus 8. Moving-state labels and all observations stay unchanged; indexing never crosses an episode. This is **anticipatory distillation on DAgger data**, not a claim that every transformed target is the immediate expert action. Exact transformations: `compress_dwell.py` and `compress_dwell8.py` in the can directory.
4. v10 initialized v4, 400 epochs; v12 initialized v10, 300 epochs. Both lr 0.0003, transition weight 30, observation noise 0.01, cosine decay, batch 1024, seed 42, log std -4.6. Native ActorCritic ELU MLP (256,128,64), 54 input features, 14 actions. Critic is not fitted by BC.

All other variants, datasets and raw selection trials remain in `.codex-logs/bc/can/`; per-run `args.json` records exact training arguments. `reproduce_commands.sh` reproduces the selected lineage from the repo root (it overwrites those experiment outputs if run). High-noise sigma 0.025 collection was only 7/150; it was not used in the selected policy. More failed-rollout DAgger labels often hurt: the shadow teacher's internal phase/command history may disagree with a learner that moves faster. Blanket five-step lookahead also failed (v9 0/10). The successful correction advances only plateau targets.

### Export and H200 command

Checkpoint: `.codex-logs/bc/can/export/ckpt/final.pt`.
Native run metadata: `.codex-logs/bc/can/export/args.json` (relative task path, run from repo root).
Transfer bundle: `.codex-logs/bc/can/can_bc_export.tar.gz` (extract at checkout root).

The export leaves all network weights and normalization mean/variance unchanged. Actor and critic normalizer counts are set to a finite 1e12 prior so native PPO changes scaling only very slowly; the original counts were 25,781. This count does not enter inference. `export/compatibility.json` records **zero maximum action difference** between v12, the export loaded by `load_run`, and a fresh native `PPOTrainer.init_from`, on 512 observations. Source/export hashes are in `export/export.json`. Native CLI smoke: one CPU iteration, 2 envs, 16 steps, exit 0; it is a load/update check, not a success evaluation. Its logged episode return is NaN because no full episodes completed in 8 steps; saved weights are finite.

Exact H200 invocation, from the checkout root (Kinema environment and CUDA/Warp must already be installed):

```bash
export OMP_NUM_THREADS=1
export SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache"
third_party/kinema/kinema-modules/.venv-kinema/bin/rlkit train \
  --task-spec "$PWD/nist_arena/can_handover_g1/task.yaml" \
  --init-from "$PWD/.codex-logs/bc/can/export/ckpt/final.pt" \
  --backend mjwarp --device cuda --envs 4096 --iters 1500 --seed 20000 \
  --run-name can_bc_dagger_h200 --runs-dir "$PWD/.codex-logs/bc/can/gpu" \
  --ppo std_type=log --ppo max_std=0.01 \
  --ppo lr=0.00001 --ppo lr_max=0.00001 --ppo desired_kl=0 \
  --ppo entropy_coef=0 --ppo obs_noise=false --ppo rollout=64 \
  --ppo save_every=25 --ppo keep_every=25

```

Or run `bash .codex-logs/bc/can/finetune_h200.sh`. This command uses the original can task, `--init-from`, `--backend mjwarp --device cuda --envs 4096`. It preserves log-standard-deviation semantics and caps exploration sigma at 0.01; keep checkpoints every 25 iterations. PPO improvement and CPU/Warp outcome parity have **not** been verified here. Native PPO has no BC anchor in this command; evaluate saved checkpoints on fresh seeds and retain the BC export as a baseline.

Re-evaluate the exported checkpoint:

```bash
OMP_NUM_THREADS=1 SCENE2MJCF_CACHE=$PWD/.codex-logs/tmp/kinema-cache \
third_party/kinema/kinema-modules/.venv-kinema/bin/python scripts/bc_eval.py \
  --task-spec nist_arena/can_handover_g1/task.yaml \
  --run-dir .codex-logs/bc/can/export \
  --out .codex-logs/bc/can/recheck --episodes 50 --seed 50000
```

Verification after work: project tests 112 passed, 1 skipped; full pytest still fails three pre-existing third-party Unitree SDK imports. `git diff --check` passes. No commits or pushes. No changes to `unity_real_scene/`, `nist_arena/*_learn`, or any can task assets. Other concurrent working-tree edits are left intact.
