"""Optional LLM-written failure analysis via Nebius AI Studio (OpenAI-compatible API).

Never changes a measured number. Output goes to analysis.md and is shown on the scorecard under a clear
"LLM-written, not a measurement" label. The key is read from NEBIUS_API_KEY at runtime and never stored.
"""
from __future__ import annotations

import json
import os
import urllib.request
from collections import Counter
from pathlib import Path

from .report import _load

BASE_URL = os.environ.get("NEBIUS_BASE_URL", "https://api.studio.nebius.com/v1")
DEFAULT_MODEL = "Qwen/Qwen3-30B-A3B-Instruct-2507"

SYSTEM = """You are a robotics test engineer writing the analysis section of a humanoid benchmark test report.
Rules:
- Use ONLY the numbers in the provided JSON. Never invent numbers, thresholds, or NIST requirements.
- Every success rate you mention must carry its n and 95% interval exactly as given.
- Tasks marked provisional have thresholds chosen by the benchmark authors, not by NIST. Say so when relevant.
- If intervals overlap, do not claim one task or controller is better.
- If the adapter is "mock", state plainly that the data is synthetic and says nothing about a real robot.
Write markdown with these sections: Summary (3 sentences), Failure modes (which tasks fail, how: falls,
timeouts, where in time), Statistical caveats (sample size, interval width), Recommended next tests (3 bullets).
Under 350 words."""


def _facts(run_dir: Path) -> dict:
    root, records, manifest, summary = _load(run_dir)
    verify = None
    if (root / "verify.json").exists():
        v = json.loads((root / "verify.json").read_text())
        verify = {k: v.get(k) for k in ("checked", "reproduced", "badge", "same_machine_as_run")}
    fail_times: dict[str, list[float]] = {}
    for r in records:
        if not r["success"]:
            fail_times.setdefault(r["task_id"], []).append(round(r["sim_time_s"], 2))
    return {
        "adapter": manifest.get("adapter", {}).get("name"),
        "robot": manifest.get("robot"), "controller": manifest.get("controller"),
        "suite": manifest.get("suite", {}).get("name"), "run_id": manifest.get("run_id"),
        "overall": summary["overall"], "categories": summary["categories"],
        "tasks": [{k: t.get(k) for k in ("task_id", "category", "provisional", "n", "successes", "success_rate",
                                         "ci_low", "ci_high", "median_time_s", "falls_mean", "failures")}
                  for t in summary["tasks"]],
        "failure_reasons": dict(Counter(r["failure_reason"] for r in records if not r["success"])),
        "failure_sim_times_s": fail_times,
        "verify": verify,
        "determinism_note": manifest.get("determinism_note"),
    }


def explain_run(run_dir: str | Path, model: str = DEFAULT_MODEL, api_key: str | None = None,
                timeout: float = 90.0) -> Path:
    key = api_key or os.environ.get("NEBIUS_API_KEY")
    if not key:
        raise SystemExit("set NEBIUS_API_KEY (Nebius AI Studio key) to use `hbench explain`")
    run_dir = Path(run_dir)
    facts = _facts(run_dir)
    body = json.dumps({
        "model": model, "temperature": 0, "seed": 0, "max_tokens": 900,
        "messages": [{"role": "system", "content": SYSTEM},
                     {"role": "user", "content": "Benchmark results JSON:\n" + json.dumps(facts, indent=1)}],
    }).encode()
    req = urllib.request.Request(f"{BASE_URL}/chat/completions", data=body, method="POST",
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        out = json.loads(resp.read())
    text = out["choices"][0]["message"]["content"].strip()
    if "<think>" in text:  # reasoning models: keep only the answer
        text = text.split("</think>")[-1].strip()
    if facts.get("adapter") == "mock":
        text = ("> **Synthetic data.** This run used the mock adapter. It exercises the pipeline and says nothing "
                "about any real robot or controller.\n\n" + text)
    path = run_dir / "analysis.md"
    path.write_text(f"<!-- model: {model} via Nebius AI Studio; temperature 0; inputs: summary stats only -->\n{text}\n")
    return path
