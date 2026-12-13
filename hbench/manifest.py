"""Everything needed to reproduce a run."""
from __future__ import annotations

import platform
import subprocess
import sys
from datetime import datetime, timezone
from importlib import metadata
from pathlib import Path
from typing import Any

from .types import SuiteConfig, trial_seed

DETERMINISM_NOTE = ("Unity physics determinism holds for the same build on the same machine. "
                    "Reruns on a different build, OS, or CPU may legitimately drift.")


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _git(*args: str) -> str | None:
    try:
        return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return None


def git_info() -> dict[str, Any]:
    commit = _git("rev-parse", "HEAD")
    status = _git("status", "--porcelain", "--untracked-files=no")
    return {"commit": commit, "dirty": bool(status) if status is not None else None}


def _cpu() -> str:
    if sys.platform == "darwin":
        out = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True)
        if out.stdout.strip():
            return out.stdout.strip()
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return platform.processor() or platform.machine()


def _gpu() -> str | None:
    try:
        out = subprocess.run(["nvidia-smi", "--query-gpu=name,driver_version", "--format=csv,noheader"],
                             capture_output=True, text=True, timeout=5)
        if out.returncode == 0 and out.stdout.strip():
            return out.stdout.strip().replace("\n", "; ")
    except Exception:
        pass
    if sys.platform == "darwin":
        return f"Apple {platform.machine()} integrated"
    return None


def packages() -> dict[str, str]:
    out = {}
    for name in ("hbench", "pyyaml", "mlagents-envs", "numpy", "torch", "protobuf", "grpcio"):
        try:
            out[name] = metadata.version(name)
        except metadata.PackageNotFoundError:
            pass
    return out


def _redact_home(obj: Any) -> Any:
    """Published results should not leak the local username: write the home folder as ~."""
    home = str(Path.home())
    if isinstance(obj, str):
        return obj.replace(home, "~")
    if isinstance(obj, dict):
        return {k: _redact_home(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_redact_home(v) for v in obj]
    return obj


def build_manifest(*, run_id: str, suite: SuiteConfig, adapter_name: str, adapter_info: dict[str, Any],
                   command: list[str], started_at: str) -> dict[str, Any]:
    per_task = {t.id: [trial_seed(suite.base_seed, i, k) for k in range(suite.trials_per_task)]
                for i, t in enumerate(suite.tasks)}
    return _redact_home({
        "run_id": run_id,
        "suite": {"name": suite.suite, "path": suite.path, "sha256": suite.sha256,
                  "n_tasks": len(suite.tasks), "trials_per_task": suite.trials_per_task},
        "adapter": {"name": adapter_name, **adapter_info},
        "robot": adapter_info.get("robot") or suite.robot,
        "controller": adapter_info.get("controller") or suite.controller,
        "controller_checksum": adapter_info.get("controller_checksum"),
        "physics": {"fixed_dt": adapter_info.get("fixed_dt", suite.fixed_dt),
                    "solver_iterations": adapter_info.get("solver_iterations"),
                    "enhanced_determinism": adapter_info.get("enhanced_determinism")},
        "seeds": {"base_seed": suite.base_seed, "trials_per_task": suite.trials_per_task,
                  "derivation": "hbench.types.trial_seed(base_seed, task_index, trial_index)",
                  "per_task": per_task},
        "git": git_info(),
        "platform": {"os": f"{platform.system()} {platform.release()}", "machine": platform.machine(),
                     "cpu": _cpu(), "gpu": _gpu(), "python": platform.python_version()},
        "packages": packages(),
        "started_at": started_at,
        "ended_at": None,
        "command": command,
        "determinism_note": DETERMINISM_NOTE,
    })
