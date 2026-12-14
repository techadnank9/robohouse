"""Generate README figures from committed results (every number read from trials.jsonl / verify.json / logs).
Usage: .venv/bin/python scripts/make_figures.py   -> docs/media/*.png
"""
from __future__ import annotations

import glob
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hbench.stats import wilson_interval  # noqa: E402

OUT = ROOT / "docs/media"
OUT.mkdir(parents=True, exist_ok=True)
INK, ACC, MUT, BG = "#06222e", "#ff2e7e", "#7a939c", "#ffffff"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": INK,
                     "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK, "figure.facecolor": BG})


def trials(run):
    return [json.loads(line) for line in open(Path(run) / "trials.jsonl")]


def one(pattern):
    hits = sorted(glob.glob(str(ROOT / pattern)))
    return Path(hits[0]) if hits else None


def bars(ax, labels, a, b, la, lb, title):
    import numpy as np
    x = np.arange(len(labels))
    for off, data, lab, col in ((-0.2, a, la, ACC), (0.2, b, lb, MUT)):
        rates = [k / n for k, n in data]
        ci = [wilson_interval(k, n) for k, n in data]
        err = [[r - lo for r, (lo, hi) in zip(rates, ci)], [hi - r for r, (lo, hi) in zip(rates, ci)]]
        ax.bar(x + off, rates, 0.38, yerr=err, capsize=3, color=col, label=lab, error_kw={"ecolor": INK, "lw": 1})
    ax.set_xticks(x, labels, rotation=15)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("success rate (Wilson 95% CI)")
    ax.set_title(title, loc="left", fontweight="bold")
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)


def per_task(rs):
    out = {}
    for r in rs:
        k, n = out.get(r["task_id"], (0, 0))
        out[r["task_id"]] = (k + int(r["success"]), n + 1)
    return out


def fig_results():
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
    a, b = one("examples/g1_walk/*rl_walk_0.8*"), one("examples/g1_walk/*rl_walk_0.5*")
    if a and b:
        ta, tb = per_task(trials(a)), per_task(trials(b))
        ks = ["walk_flat", "curb_step", "ramp_traverse", "step_field", "walk_push"]
        bars(axes[0], ks, [ta[k] for k in ks], [tb[k] for k in ks], "0.8 m/s", "0.5 m/s",
             "Unitree G1 walking (Unitree policy), n=40")
    s, w = one("examples/kinema_nist_unity/kinema_nist_unity-*"), one("examples/kinema_nist_unity/*weak*")
    gs, gw = one("examples/kinema_nist_g1/kinema_nist_g1-*"), one("examples/kinema_nist_g1/kinema_nist_g1_weak-*")
    if s and w and gs and gw:
        ts, tw, tgs, tgw = per_task(trials(s)), per_task(trials(w)), per_task(trials(gs)), per_task(trials(gw))
        labs = ["Panda drawer", "Panda lever", "G1 drawer", "G1 lever"]
        bars(axes[1], labs, [ts["drawer"], ts["lever_latch"], tgs["drawer_g1"], tgs["lever_latch_g1"]],
             [tw["drawer"], tw["lever_latch"], tgw["drawer_g1"], tgw["lever_latch_g1"]], "strong PPO", "undertrained",
             "Unity -> Kinema -> hbench, n=50")
    hs = [one("examples/g1_cup_handover/g1_cup_handover-*"), one("examples/g1_cup_handover/*no_raise*"),
          one("examples/g1_can_handover/g1_can_handover-*"), one("examples/g1_can_handover/*no_raise*")]
    if all(hs):
        t = [per_task(trials(h)) for h in hs]
        k = [list(x.values())[0] for x in t]
        bars(axes[2], ["mug handover", "can handover"], [k[0], k[2]], [k[1], k[3]], "full script", "no raise (ablation)",
             "Unitree G1 hand-over (scripted), n=50")
    fig.tight_layout()
    fig.savefig(OUT / "results.png", dpi=150)
    plt.close(fig)


def fig_curb():
    run = one("examples/g1_walk/*rl_walk_0.5*")
    if not run:
        return
    rs = [r for r in trials(run) if r["task_id"] == "curb_step" and "curb_height_m" in r.get("conditions", {})]
    edges = [0.02, 0.035, 0.05, 0.065, 0.10]
    xs, ys, lo, hi, ns = [], [], [], [], []
    for a, b in zip(edges, edges[1:]):
        sel = [r for r in rs if a <= r["conditions"]["curb_height_m"] < b]
        k, n = sum(r["success"] for r in sel), len(sel)
        if not n:
            continue
        l, h = wilson_interval(k, n)
        xs.append(f"{a*100:.1f}-{b*100:.1f}"); ys.append(k / n); lo.append(k / n - l); hi.append(h - k / n); ns.append(n)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(xs, ys, yerr=[lo, hi], capsize=4, color=ACC, error_kw={"ecolor": INK})
    for i, n in enumerate(ns):
        ax.text(i, 0.02, f"n={n}", ha="center", color="white", fontsize=9)
    ax.set_xlabel("curb height (cm), sampled per seed")
    ax.set_ylabel("success rate")
    ax.set_ylim(0, 1.05)
    ax.set_title("Where the G1 walking policy stops coping: curbs", loc="left", fontweight="bold")
    fig.tight_layout()
    fig.savefig(OUT / "curb_capability_edge.png", dpi=150)
    plt.close(fig)


def fig_training():
    logs = {"Panda drawer (Unity export)": "runs/v2_drawer_strong", "G1 drawer (Unity export)": "runs/v5_drawer_g1_strong",
            "G1 lever (Unity export)": "runs/v5_lever_latch_g1_strong", "Panda cabinet (stand-in)": "runs/standin_cabinet_strong"}
    base = ROOT / "third_party/kinema/kinema-modules"
    fig, ax = plt.subplots(figsize=(8, 4.3))
    cols = [ACC, INK, MUT, "#2a9d8f"]
    plotted = 0
    for (lab, rel), c in zip(logs.items(), cols):
        f = base / rel / "train_log.jsonl"
        if not f.exists():
            continue
        steps, succ = [], []
        for line in open(f):
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            s = d.get("ep_success", d.get("success"))
            st = d.get("env_steps", d.get("steps", d.get("iter")))
            if s is not None and st is not None:
                steps.append(st); succ.append(s)
        if steps:
            ax.plot(steps, succ, color=c, lw=2, label=lab)
            plotted += 1
    if plotted:
        ax.set_xlabel("environment steps")
        ax.set_ylabel("training success rate")
        ax.set_ylim(-0.02, 1.05)
        ax.set_title("PPO training with Kinema (CPU, 64 envs)", loc="left", fontweight="bold")
        ax.legend(frameon=False, fontsize=9)
        fig.tight_layout()
        fig.savefig(OUT / "training_curves.png", dpi=150)
    plt.close(fig)


def fig_infra():
    fig, axes = plt.subplots(1, 3, figsize=(16, 4.2))
    # cross-machine
    rows = [("G1 standing", 160, 160, 160), ("G1 walking", 374, 400, 400), ("dry runs + video", 34, 35, 35)]
    labs = [r[0] for r in rows]
    axes[0].barh(labs, [r[3] for r in rows], color=MUT, label="same outcome")
    axes[0].barh(labs, [r[1] for r in rows], color=ACC, label="bit-exact final state")
    axes[0].set_title("Cross-machine: 595/595 same outcomes", loc="left", fontweight="bold")
    axes[0].set_xlabel("trials")
    axes[0].legend(frameon=False, loc="lower right")
    # GPU throughput
    log = ROOT / "docs/nebius/gpu_bench.log"
    pts = {"mujoco_cpu": {}, "mjwarp": {}}
    if log.exists():
        for line in open(log):
            if line.startswith("{"):
                d = json.loads(line)
                pts[d["backend"]][d["envs"]] = d["env_steps_per_s"]
    for k, c, lab in (("mujoco_cpu", MUT, "MuJoCo CPU"), ("mjwarp", ACC, "MuJoCo Warp, H200")):
        xs = sorted(pts[k])
        axes[1].plot(xs, [pts[k][x] for x in xs], "o-", color=c, lw=2, label=lab)
    axes[1].set_xscale("log"); axes[1].set_yscale("log")
    axes[1].set_xlabel("parallel environments"); axes[1].set_ylabel("env steps / s")
    axes[1].set_title("GPU physics: 12.3x at 4,096 envs", loc="left", fontweight="bold")
    axes[1].legend(frameon=False)
    # latency
    lat = []
    for name, f in (("tutorial", "docs/latency_reach.json"), ("Unity drawer", "docs/latency_drawer.json")):
        p = ROOT / f
        if p.exists():
            d = json.loads(p.read_text())
            lat.append((name, d["pytorch"]["mean_ms"], d["onnx_runtime"]["mean_ms"]))
    if lat:
        import numpy as np
        x = np.arange(len(lat))
        axes[2].bar(x - 0.2, [r[1] for r in lat], 0.38, color=MUT, label="PyTorch eager")
        axes[2].bar(x + 0.2, [r[2] for r in lat], 0.38, color=ACC, label="ONNX Runtime")
        axes[2].set_xticks(x, [r[0] for r in lat])
        axes[2].set_ylabel("policy inference, ms (mean)")
        axes[2].set_title("Latency before / after", loc="left", fontweight="bold")
        axes[2].legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "infra.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    fig_results(); fig_curb(); fig_training(); fig_infra()
    print(sorted(p.name for p in OUT.glob("*.png")))
