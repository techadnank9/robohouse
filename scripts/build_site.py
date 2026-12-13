"""Assemble a static results site in site/ from examples/: landing page, leaderboard, scorecards, compare pages, videos.
Every number on the landing page is computed from trials.jsonl / verify.json here, never typed in.
Usage: .venv/bin/python scripts/build_site.py
"""
from __future__ import annotations

import json
import shutil
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hbench.leaderboard import build_leaderboard  # noqa: E402
from hbench.power import _paired, mcnemar_exact_p  # noqa: E402
from hbench.stats import wilson_interval  # noqa: E402

EX, SITE = ROOT / "examples", ROOT / "site"
REPO_URL = "https://github.com/techadnank9/robohouse"


def runs():
    for m in sorted(EX.glob("*/*/manifest.json")):
        yield m.parent


def load(run):
    recs = [json.loads(l) for l in (run / "trials.jsonl").read_text().splitlines() if l.strip()]
    ver = json.loads((run / "verify.json").read_text()) if (run / "verify.json").exists() else None
    man = json.loads((run / "manifest.json").read_text())
    return recs, ver, man


def rate(recs, task):
    rs = [r for r in recs if r["task_id"] == task]
    k, n = sum(r["success"] for r in rs), len(rs)
    lo, hi = wilson_interval(k, n)
    return k, n, lo, hi


def curve(recs, task, key, edges):
    out = []
    for a, b in zip(edges, edges[1:]):
        rs = [r for r in recs if r["task_id"] == task and a <= abs(r.get("conditions", {}).get(key, -1)) < b]
        k, n = sum(r["success"] for r in rs), len(rs)
        lo, hi = wilson_interval(k, n) if n else (0, 1)
        out.append((a, b, k, n, lo, hi))
    return out


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir()
    # copy run artifacts (html + mp4 only; SVG traces are already inlined into scorecards)
    for run in runs():
        dst = SITE / run.relative_to(ROOT)
        dst.mkdir(parents=True, exist_ok=True)
        for f in ("scorecard.html", "manifest.json", "verify.json", "trials.jsonl", "suite.yaml"):
            if (run / f).exists():
                shutil.copy2(run / f, dst / f)
        for c in run.glob("compare_*/compare.html"):
            (dst / c.parent.name).mkdir(exist_ok=True)
            shutil.copy2(c, dst / c.parent.name / "compare.html")
        for v in (run / "videos").glob("*.mp4"):
            (dst / "videos").mkdir(exist_ok=True)
            shutil.copy2(v, dst / "videos" / v.name)
    build_leaderboard([EX], SITE / "lb")
    lb = (SITE / "lb" / "leaderboard.html").read_text().replace('href="../examples/', 'href="examples/')
    (SITE / "leaderboard.html").write_text(lb)
    shutil.rmtree(SITE / "lb")

    walk = {p.name.split("-")[2]: p for p in (EX / "g1_walk").glob("*/") if (p / "trials.jsonl").exists()}
    slow, fast = walk.get("rl_walk_0.5"), walk.get("rl_walk_0.8")
    rs_slow, v_slow, _ = load(slow)
    rs_fast, v_fast, _ = load(fast)
    paired = _paired(slow, fast)
    total_checked = total_rep = 0
    for run in runs():
        _, v, man = load(run)
        if v and man["adapter"]["name"] != "mock":  # real physics only; mock is synthetic
            total_checked += v["checked"]
            total_rep += v["reproduced"]
    tasks = ["walk_flat", "curb_step", "ramp_traverse", "step_field", "walk_push"]
    nist = {"curb_step": "Curbs", "ramp_traverse": "Ramps", "step_field": "Step fields", "walk_flat": "control", "walk_push": "not in NIST list"}

    def pct(k, n):
        return f"{k}/{n}"

    rows = []
    for t in tasks:
        a, b = rate(rs_slow, t), rate(rs_fast, t)
        pairs, oa, ob = paired.get(t, (0, 0, 0))
        p = mcnemar_exact_p(oa, ob)
        rows.append(f"<tr><td>{t}<small>{nist[t]}</small></td>"
                    f"<td><b>{pct(a[0], a[1])}</b><small>[{a[2]:.0%}, {a[3]:.0%}]</small></td>"
                    f"<td><b>{pct(b[0], b[1])}</b><small>[{b[2]:.0%}, {b[3]:.0%}]</small></td>"
                    f"<td class='{'hit' if p < 0.05 else ''}'>p={p:.3g}<small>{oa} seeds only 0.5 passed, {ob} only 0.8</small></td></tr>")
    curb = curve(rs_slow, "curb_step", "curb_height_m", [0.02, 0.035, 0.05, 0.065, 0.08, 0.1])
    bars = "".join(
        f"<div class='bar'><span class='lab'>{a*100:.1f}–{b*100:.1f} cm</span>"
        f"<span class='track'><span class='fill' style='width:{(k/n if n else 0)*100:.0f}%'></span>"
        f"<span class='ci' style='left:{lo*100:.0f}%;width:{(hi-lo)*100:.0f}%'></span></span>"
        f"<span class='val'>{(k/n if n else 0):.0%} <small>n={n}</small></span></div>"
        for a, b, k, n, lo, hi in curve(rs_slow, "curb_step", "curb_height_m", [0.02, 0.035, 0.05, 0.065, 0.1]))
    vid_runs = sorted((EX / "g1_walk_videos").glob("*/videos/*.mp4")) + sorted((EX / "mujoco_g1").glob("*hold_stiff*/videos/push_recovery_lateral*.mp4"))[:1]
    vids = []
    seen = set()
    for v in vid_runs:
        task = v.name.split("_seed")[0]
        if task in seen:
            continue
        seen.add(task)
        rel = v.relative_to(ROOT)
        vids.append(f"<figure><video src='{escape(str(rel))}' muted loop playsinline controls preload='metadata'></video><figcaption>{escape(task)}</figcaption></figure>")
    links = []
    for run in runs():
        _, v, man = load(run)
        badge = f"{v['reproduced']}/{v['checked']} reproduced" if v else "not verified"
        rel = run.relative_to(ROOT)
        links.append(f"<li><a href='{escape(str(rel))}/scorecard.html'>{escape(man['run_id'])}</a> <small>{escape(man['adapter']['name'])} · {badge}</small></li>")
    # Unity -> Kinema -> hbench (Kaushik's Unity exports) and the stand-in arena, computed from trials
    def arena_rows(folder, label_note):
        strong = [p for p in (EX / folder).glob("*/") if "weak" not in p.name and "standin-" not in p.name.replace("nist_standin", "") and (p / "trials.jsonl").exists()]
        weak = [p for p in (EX / folder).glob("*/") if "weak" in p.name and (p / "trials.jsonl").exists()]
        if not strong or not weak:
            return ""
        rs_s, _, _ = load(strong[0]); rs_w, _, _ = load(weak[0]); pr = _paired(strong[0], weak[0])
        out = []
        for t in sorted({r["task_id"] for r in rs_s}):
            a, b = rate(rs_s, t), rate(rs_w, t)
            pairs, oa, ob = pr.get(t, (0, 0, 0)); pv = mcnemar_exact_p(oa, ob)
            out.append(f"<tr><td>{t}<small>{label_note}</small></td><td><b>{a[0]}/{a[1]}</b><small>[{a[2]:.0%}, {a[3]:.0%}]</small></td>"
                       f"<td><b>{b[0]}/{b[1]}</b><small>[{b[2]:.0%}, {b[3]:.0%}]</small></td>"
                       f"<td class='{'hit' if pv < 0.05 else ''}'>p={pv:.2g}<small>{oa} seeds only strong passed, {ob} only weak</small></td></tr>")
        return "".join(out)
    unity_rows = arena_rows("kinema_nist_unity", "Unity scene, Kinema export")
    standin_rows = arena_rows("kinema_nist_g1", "Unitree G1, Unity scene") + arena_rows("kinema_nist_standin", "MuJoCo stand-in")
    lat = json.loads((ROOT / "docs/latency_reach.json").read_text()) if (ROOT / "docs/latency_reach.json").exists() else None
    lat_html = ""
    if lat:
        pt, ox, ph = lat["pytorch"], lat["onnx_runtime"], lat["physics_step"]
        lat_html = (f"<div class='scroll'><table><thead><tr><th>Runtime</th><th>Policy mean</th><th>p99</th><th>Control loop (policy + physics)</th></tr></thead><tbody>"
                    f"<tr><td>Before: PyTorch eager</td><td><b>{pt['mean_ms']:.4f} ms</b></td><td>{pt['p99_ms']:.4f} ms</td><td>{pt['control_loop_hz']:,.0f} Hz</td></tr>"
                    f"<tr><td>After: ONNX Runtime</td><td><b>{ox['mean_ms']:.4f} ms</b></td><td>{ox['p99_ms']:.4f} ms</td><td>{ox['control_loop_hz']:,.0f} Hz</td></tr>"
                    f"</tbody></table></div><p class='note'>{lat['speedup_mean']:.1f}x faster inference over {pt['calls']:,} calls; actions match to {lat['action_max_abs_diff']:.1e}. "
                    f"Physics is {ph['mean_ms']:.3f} ms per step, so the whole loop gains only {100*(ox['control_loop_hz']/pt['control_loop_hz']-1):.1f}%. Required: {lat['required_hz']:.0f} Hz.</p>")
    html = TEMPLATE.format(unity_rows=unity_rows, standin_rows=standin_rows, lat_html=lat_html,
        checked=total_checked, rep=total_rep, rows="".join(rows), bars=bars, vids="".join(vids),
        links="".join(links), repo=REPO_URL,
        slow_curb=pct(*rate(rs_slow, "curb_step")[:2]), fast_curb=pct(*rate(rs_fast, "curb_step")[:2]),
    )
    (SITE / "index.html").write_text(html)
    # keep only videos some page actually embeds
    import re
    used = set()
    for h in SITE.rglob("*.html"):
        for a, b in re.findall(r"<video src=\"([^\"]+)\"|<video src='([^']+)'", h.read_text()):
            used.add((h.parent / (a or b)).resolve())
    for v in SITE.rglob("*.mp4"):
        if v.resolve() not in used:
            v.unlink()
    n_files = sum(1 for _ in SITE.rglob("*") if _.is_file())
    print(f"site/: {n_files} files, {sum(f.stat().st_size for f in SITE.rglob('*') if f.is_file())/1e6:.1f} MB")


TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>hbench: reproducible humanoid benchmark</title>
<meta name="claude:search" content="Results site for hbench, a reproducible humanoid robot benchmark runner built at a robotics hackathon. Shows a Unitree G1 walking policy tested on seeded curbs, ramps, step fields and pushes in MuJoCo, with success rates, confidence intervals, a difficulty curve and paired controller comparison. Links to full lab-style scorecards, a leaderboard and trial videos.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#dff1f7,#06222e);--ink:light-dark(#06222e,#dff1f7);--pane:light-dark(#ffffff,#0b3242);--mut:light-dark(#3d5a66,#9fc3d0);--hot:#ff2e7e;--line:light-dark(#b9d9e4,#174a5c)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1240px;margin:0 auto;padding:28px 20px 60px}}
h1,h2{{font-family:'Space Grotesk',system-ui,sans-serif;line-height:1.05;margin:0 0 12px}}
h1{{font-size:clamp(32px,5vw,52px);font-weight:700}}h2{{font-size:clamp(24px,3vw,32px);font-weight:500;margin-top:44px}}
p{{max-width:68ch}}a{{color:inherit;text-decoration-color:var(--hot);text-underline-offset:3px}}
.hero{{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:28px;align-items:center}}
@media(max-width:820px){{.hero{{grid-template-columns:minmax(0,1fr)}}}}
.big{{font:700 clamp(56px,9vw,104px)/1 'Space Grotesk',sans-serif;color:var(--hot)}}
.kpi{{display:flex;flex-wrap:wrap;gap:28px;margin:18px 0}}.kpi div{{display:flex;flex-direction:column}}.kpi b{{font:700 30px 'Space Grotesk',sans-serif}}.kpi span{{color:var(--mut);font-size:14px}}
.vids{{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}}
figure{{margin:0;background:var(--pane);padding:8px;border-radius:6px}}video{{width:100%;display:block;border-radius:4px}}figcaption{{font-size:13px;color:var(--mut);padding-top:4px}}
.hero figure video{{aspect-ratio:16/9}}
table{{width:100%;border-collapse:collapse;background:var(--pane)}}th,td{{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}}
td small{{display:block;color:var(--mut);font-size:13px}}th{{font-size:14px;color:var(--mut);font-weight:600}}td.hit{{color:var(--hot);font-weight:600}}
.scroll{{overflow-x:auto}}
.bar{{display:grid;grid-template-columns:7.5em minmax(0,1fr) 6em;gap:12px;align-items:center;margin:8px 0}}
.track{{position:relative;height:22px;background:var(--pane);border-radius:3px}}.fill{{position:absolute;inset:0 auto 0 0;background:var(--hot);border-radius:3px}}
.ci{{position:absolute;top:9px;height:4px;background:var(--ink);opacity:.45}}.lab,.val{{font-size:14px}}.val small{{color:var(--mut)}}
ul{{padding-left:18px}}li{{margin:6px 0}}li small{{color:var(--mut)}}
code{{background:var(--pane);padding:2px 6px;border-radius:4px;overflow-wrap:anywhere}}
.note{{color:var(--mut);font-size:14px}}
</style></head><body><main>
<section class="hero">
<div>
<h1>Humanoid claims are marketing videos. This is a results file you can rerun.</h1>
<p>hbench runs a humanoid through seeded, NIST-style tasks and writes a scorecard anyone can regenerate to the same numbers. Built in one day at RoboHouse Hack, Track 3.</p>
<div class="kpi"><div><b>{rep}/{checked}</b><span>real-physics trials reproduced exactly by <code>hbench verify</code></span></div>
<div><b>{slow_curb} → {fast_curb}</b><span>curb success, 0.5 vs 0.8 m/s command</span></div></div>
<p class="note">Simulation only (MuJoCo). Robot: Unitree G1 with Unitree's pretrained walking policy, unmodified. All thresholds are ours and provisional; NIST publishes the task list, not pass criteria.</p>
</div>
<div class="vids">{vids}</div>
</section>

<h2>The capability edge: curbs</h2>
<p>Each trial samples its curb height from the seed. Success rate by height, Wilson 95% interval as the dark band (rl_walk_0.5, 40 trials):</p>
{bars}

<h2>Same seeds, paired test</h2>
<p>Both controllers saw identical terrain on every seed, so outcomes pair up. Exact McNemar counts seeds where only one controller passed.</p>
<div class="scroll"><table><thead><tr><th>Task (NIST proxy)</th><th>rl_walk_0.5 [95% CI]</th><th>rl_walk_0.8 [95% CI]</th><th>Paired exact McNemar</th></tr></thead><tbody>{rows}</tbody></table></div>

<h2>Unity → Kinema → hbench: NIST-style manipulation</h2>
<p>Drawer and lever latch authored in the Unity Editor and exported with Unity's Kinema exporter (our scenes, not the official NIST arena), for a Panda arm and for the Unitree G1's right arm (torso braced), plus a MuJoCo stand-in for cabinet and door. A strong PPO policy vs an undertrained one (25 iterations; 100 for G1), 50 seeded trials each, same seeds.</p>
<div class="scroll"><table><thead><tr><th>Task</th><th>Strong [95% CI]</th><th>Weak [95% CI]</th><th>Paired exact McNemar</th></tr></thead><tbody>{unity_rows}{standin_rows}</tbody></table></div>
<p class="note">A task where both pass (lever latch) does not separate controllers: its threshold is too easy from the arm's start pose. All thresholds are ours (provisional).</p>

<h2>Latency before and after</h2>
{lat_html}

<h2>Full reports</h2>
<p><a href="leaderboard.html">Leaderboard</a> across every run. Each scorecard has per-task intervals, difficulty curves, a failure gallery, trial videos, an LLM-written analysis (Nebius AI Studio, labelled) and the exact command plus manifest to regenerate it.</p>
<ul>{links}</ul>
<p>Code, suites and the Unity / ROS / MuJoCo adapters: <a href="{repo}">{repo}</a>. Reproduce: <code>bash scripts/demo.sh</code></p>
</main></body></html>
"""

if __name__ == "__main__":
    main()
