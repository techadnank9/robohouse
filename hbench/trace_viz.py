"""Per-trial top-down trace as a self-contained animated SVG. A video stand-in when the sim gives no frames."""
from __future__ import annotations

from html import escape
from pathlib import Path


def trace_svg(pose_trace: list[list[float]], events: list[dict], *, title: str, success: bool,
              reason: str | None, goal: float | None = None, w: int = 520, h: int = 220) -> str:
    pts = [(p[1], p[2]) for p in pose_trace if len(p) >= 3] or [(0.0, 0.0)]
    torso = [(p[0], p[3]) for p in pose_trace if len(p) >= 4]
    xs = [x for x, _ in pts] + ([goal] if goal else []) + [0.0]
    ys = [y for _, y in pts] + [0.5, -0.5]
    x0, x1 = min(xs) - 0.3, max(xs) + 0.3
    yr = max(abs(min(ys)), abs(max(ys)), 0.5) * 1.2
    pw, ph = w - 40, h - 80

    def X(x): return 20 + (x - x0) / (x1 - x0 or 1) * pw
    def Y(y): return 30 + (yr - y) / (2 * yr) * ph

    path = " ".join(f"{'M' if i == 0 else 'L'}{X(x):.1f},{Y(y):.1f}" for i, (x, y) in enumerate(pts))
    color = "#2f6f3e" if success else "#a33b2f"
    dur = max(pose_trace[-1][0] if pose_trace else 1.0, 1.0)
    label = "PASS" if success else f"FAIL: {reason}"
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
             f'font-family="ui-monospace,Menlo,monospace" font-size="11">',
             f'<rect width="{w}" height="{h}" fill="#fbfaf7" stroke="#ccc"/>',
             f'<text x="20" y="18" fill="#222">{escape(title)}</text>',
             f'<text x="{w-20}" y="18" fill="{color}" text-anchor="end">{escape(label)}</text>',
             f'<line x1="20" y1="{Y(0):.1f}" x2="{w-20}" y2="{Y(0):.1f}" stroke="#ddd" stroke-dasharray="4 4"/>']
    if goal:
        parts.append(f'<line x1="{X(goal):.1f}" y1="30" x2="{X(goal):.1f}" y2="{30+ph}" stroke="#2f6f3e" stroke-width="2" opacity=".5"/>'
                     f'<text x="{X(goal)+3:.1f}" y="40" fill="#2f6f3e">goal</text>')
    parts.append(f'<path id="p" d="{path}" fill="none" stroke="{color}" stroke-width="2"/>')
    parts.append(f'<circle r="5" fill="{color}"><animateMotion dur="{min(dur, 8):.2f}s" repeatCount="indefinite" '
                 f'keyPoints="0;1;1" keyTimes="0;0.85;1" calcMode="linear"><mpath href="#p"/></animateMotion></circle>')
    for e in events:
        if e.get("type") in ("fall", "out_of_bounds", "timeout") and pts:
            fx, fy = pts[-1]
            parts.append(f'<text x="{X(fx):.1f}" y="{Y(fy)-8:.1f}" fill="#a33b2f" text-anchor="middle">✕ {escape(e["type"])} @ {e.get("t", 0):.2f}s</text>')
    if torso:
        tmax = max(t for t, _ in torso) or 1
        sy = h - 12
        spark = " ".join(f"{'M' if i == 0 else 'L'}{20 + t / tmax * pw:.1f},{sy - z * 30:.1f}" for i, (t, z) in enumerate(torso))
        parts.append(f'<text x="20" y="{h-48}" fill="#777">torso height</text><path d="{spark}" fill="none" stroke="#557" stroke-width="1"/>')
    parts.append("</svg>")
    return "".join(parts)


def write_trace(video_dir: Path, task_id: str, trial_index: int, raw, goal: float | None) -> str:
    video_dir.mkdir(parents=True, exist_ok=True)
    name = f"{task_id}_{trial_index:03d}.svg"
    (video_dir / name).write_text(trace_svg(raw.pose_trace, raw.events, title=f"{task_id} · trial {trial_index}",
                                            success=raw.success, reason=raw.failure_reason, goal=goal))
    return f"videos/{name}"
