"""Per-trial metrics: turn an adapter's TrialRaw into a TrialRecord."""
from __future__ import annotations

from typing import Optional

from .hashing import state_hash
from .types import FAILURE_REASONS, TaskConfig, TrialRaw, TrialRecord


def to_record(raw: TrialRaw, *, run_id: str, task: TaskConfig, seed: int, trial_index: int,
              wall_time_s: float) -> TrialRecord:
    reason: Optional[str] = None if raw.success else (raw.failure_reason or "task_failed")
    if reason is not None and reason not in FAILURE_REASONS:
        reason = "task_failed"
    falls = raw.falls or sum(1 for e in raw.events if e.get("type") == "fall")
    conditions: dict = {}
    for e in raw.events:  # seeded difficulty the sim reported: terrain dims, push force, slope
        if e.get("type") in ("task_start", "push"):
            for k, v in e.items():
                if k in ("t", "type"):
                    continue
                conditions[k if e["type"] == "task_start" else f"push_{k}"] = v
    timing = dict(getattr(raw, "timing", {}) or {})
    for k in list(conditions):
        if "latency" in k or "_ms_" in k or k.endswith("_ms"):
            timing[k] = conditions.pop(k)   # wall-clock numbers are timing, not seeded difficulty
        elif k.endswith("_path"):
            conditions.pop(k)               # absolute local paths: keep hashes, not the user's filesystem
    return TrialRecord(
        run_id=run_id, task_id=task.id, category=task.category, seed=seed, trial_index=trial_index,
        success=bool(raw.success), failure_reason=reason, sim_time_s=round(float(raw.sim_time_s), 6),
        wall_time_s=round(wall_time_s, 4), falls=int(falls), distance_m=float(raw.distance_m),
        path_deviation_m=float(raw.path_deviation_m), energy_proxy=float(raw.energy_proxy),
        state_hash=state_hash(raw.final_state), video_path=raw.video_path, provisional=task.provisional,
        conditions=conditions, timing=timing,
    )


def crash_record(*, run_id: str, task: TaskConfig, seed: int, trial_index: int, wall_time_s: float,
                 error: str) -> TrialRecord:
    return TrialRecord(
        run_id=run_id, task_id=task.id, category=task.category, seed=seed, trial_index=trial_index,
        success=False, failure_reason="crash", sim_time_s=0.0, wall_time_s=round(wall_time_s, 4), falls=0,
        distance_m=0.0, path_deviation_m=0.0, energy_proxy=0.0, state_hash="crash:" + error[:80],
        video_path=None, provisional=task.provisional,
    )
