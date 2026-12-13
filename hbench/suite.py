from __future__ import annotations

from pathlib import Path

import yaml

from .hashing import file_sha256
from .types import SuiteConfig, TaskConfig

VALID_CATEGORIES = {"mobility", "manipulation", "loco_manipulation"}
REQUIRED = ("id", "category", "scene", "timeout_s", "success", "source")


def load_suite(path: str | Path) -> SuiteConfig:
    path = Path(path)
    data = yaml.safe_load(path.read_text())
    tasks = []
    seen = set()
    for i, t in enumerate(data.get("tasks") or []):
        missing = [k for k in REQUIRED if k not in t]
        if missing:
            raise ValueError(f"{path}: task #{i} missing {missing}")
        if t["category"] not in VALID_CATEGORIES:
            raise ValueError(f"{path}: task {t['id']} bad category {t['category']}")
        if t["id"] in seen:
            raise ValueError(f"{path}: duplicate task id {t['id']}")
        seen.add(t["id"])
        tasks.append(TaskConfig(
            id=str(t["id"]), category=t["category"], scene=str(t["scene"]),
            timeout_s=float(t["timeout_s"]), success=str(t["success"]), source=str(t["source"]),
            provisional=bool(t.get("provisional", True)), params=dict(t.get("params") or {}),
            description=str(t.get("description", "")),
        ))
    if not tasks:
        raise ValueError(f"{path}: no tasks")
    return SuiteConfig(
        suite=str(data.get("suite", path.stem)),
        trials_per_task=int(data.get("trials_per_task", 10)),
        base_seed=int(data.get("base_seed", 0)),
        tasks=tasks,
        robot=str(data.get("robot", "unknown")),
        controller=str(data.get("controller", "unknown")),
        fixed_dt=float(data.get("fixed_dt", 0.02)),
        path=str(path),
        sha256=file_sha256(str(path)),
    )
