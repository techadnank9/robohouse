"""Pull PPO training logs from the Nebius GPU VM and write docs/training/STATUS.md + a curve PNG.
Usage: .venv/bin/python scripts/training_status.py [run_glob=can_learn_gpu_s*]
Needs ssh key ~/.ssh/hbench_nebius and HBENCH_VM (default hbench@204.12.190.200)."""
import json, os, subprocess, sys, time
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/training"; OUT.mkdir(parents=True, exist_ok=True)
VM = os.environ.get("HBENCH_VM", "hbench@204.12.190.200")
GLOB = sys.argv[1] if len(sys.argv) > 1 else "can_v2_gpu_s*"
RUNS = "Documents/robohouse-hbench/third_party/kinema/kinema-modules/runs"
cmd = (f"cd {RUNS} && for d in $(ls -d {GLOB} 2>/dev/null); do echo \"###$d\"; cat $d/train_log.jsonl; done; "
       "echo '###GPU'; nvidia-smi --query-gpu=utilization.gpu,memory.used --format=csv,noheader")
raw = subprocess.run(["ssh", "-o", "ConnectTimeout=20", "-i", str(Path.home() / ".ssh/hbench_nebius"), VM, cmd],
                     capture_output=True, text=True, timeout=120).stdout
runs, cur, gpu = {}, None, ""
for line in raw.splitlines():
    if line.startswith("###"):
        cur = line[3:]; runs.setdefault(cur, []); continue
    if cur == "GPU":
        gpu += line.strip(); continue
    try:
        d = json.loads(line)
        if "iter" in d: runs[cur].append(d)
    except Exception:
        pass
runs.pop("GPU", None)
TERMS = {"expr_0": "reach L", "expr_1": "reach R", "expr_2": "reach both", "expr_3": "touch one", "expr_4": "touch both",
         "expr_5": "lift (gripped)", "expr_6": "carry to person", "expr_7": "pin on body (penalty, v2)",
         "success_7": "success bonus (v1)", "success_8": "success bonus (v2)"}
now = time.strftime("%Y-%m-%d %H:%M %Z")
md = [f"# GPU training status (auto-updated)", "",
      f"Updated {now}. Task: `nist_arena/can_handover_g1_learn2` (v2: upright-gated grip/lift/carry rewards, penalty for pinning the can against the body, can-tilt termination at 70 deg, scripted controller passes 10/10 under these rules; braced Unitree G1 picks up the can and holds it at "
      f"the handover point; staged rewards, same success test as the benchmark task). PPO (rlkit), MuJoCo Warp on one "
      f"NVIDIA H200 (Nebius), 4,096 parallel envs. GPU now: {gpu or 'n/a'}.", "",
      "| run | iteration | env steps | steps/s | episode return | episode length | **success** |",
      "|---|---:|---:|---:|---:|---:|---:|"]
for name, rows in sorted(runs.items()):
    if not rows: md.append(f"| {name} | starting | | | | | |"); continue
    r = rows[-1]
    md.append(f"| {name} | {r['iter']} | {r['env_steps']:,} | {r.get('steps_per_s', 0):,} | {r.get('ep_return', 0):.2f} | "
              f"{r.get('ep_length', 0):.0f} | **{100 * r.get('ep_success', 0):.1f}%** |")
md += ["", "Reward terms, latest (per step, after weights; what the policy has learned to do):", "",
       "| run | " + " | ".join(TERMS.values()) + " |", "|---|" + "---:|" * len(TERMS)]
for name, rows in sorted(runs.items()):
    if rows:
        t = rows[-1].get("terms", {})
        md.append(f"| {name} | " + " | ".join(f"{t.get(k, 0):.3f}" for k in TERMS) + " |")
md += ["", "![training curves](training_curves.png)", "",
       "v1 (`can_learn_gpu_s*`, stopped at iteration ~200): learned to drag the can off the table, tip it and pin it against "
       "its belly with both forearms, which paid the contact reward without a lift. v2 blocks that. Reading it: `reach` rising means the wrists find the can; `touch both` means the clamp; `lift` and `carry` are "
       "the pick-up and the move to the person; success needs the can within 4 cm of the handover point, both wrists "
       "touching, held for 10 steps. Earlier run on the original rewards: 0% after 59M steps (the policy learned to knock "
       "the object off the table to end episodes early); see `.codex-logs/policy_report.md`."]
(OUT / "STATUS.md").write_text("\n".join(md) + "\n")
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
for name, rows in sorted(runs.items()):
    if not rows: continue
    x = [r["env_steps"] / 1e6 for r in rows]
    ax[0].plot(x, [100 * r.get("ep_success", 0) for r in rows], label=name)
    ax[1].plot(x, [r.get("ep_return", 0) for r in rows], label=name)
    ax[2].plot(x, [r.get("terms", {}).get("expr_4", 0) for r in rows], label=name)
for a, t in zip(ax, ["success %", "episode return", "both wrists touching (reward/step)"]):
    a.set_title(t); a.set_xlabel("env steps (M)"); a.legend(fontsize=8)
fig.tight_layout(); fig.savefig(OUT / "training_curves.png", dpi=110)
print("runs", {k: (v[-1]["iter"] if v else None) for k, v in runs.items()})
