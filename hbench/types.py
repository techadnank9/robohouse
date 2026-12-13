"""Shared contracts. Every module imports from here. Do not change field names without updating CONTRACT.md."""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any, Literal, Optional

Category = Literal["mobility", "manipulation", "loco_manipulation"]

FAILURE_REASONS = ("fall", "timeout", "out_of_bounds", "crash", "task_failed")


@dataclass
class TaskConfig:
    id: str
    category: Category
    scene: str
    timeout_s: float
    success: str                    # success predicate name, e.g. reached_goal_without_fall
    source: str                     # URL or "workshop scene"
    provisional: bool = True
    params: dict[str, Any] = field(default_factory=dict)  # apparatus dims, goal distance, etc.
    description: str = ""


@dataclass
class SuiteConfig:
    suite: str
    trials_per_task: int
    base_seed: int
    tasks: list[TaskConfig]
    robot: str = "unknown"
    controller: str = "unknown"
    fixed_dt: float = 0.02          # physics step seconds
    path: str = ""                  # file path it was loaded from
    sha256: str = ""                # hash of the suite file bytes


@dataclass
class StepInfo:
    sim_time_s: float
    torso_height_m: float = 0.0
    events: list[str] = field(default_factory=list)


@dataclass
class TrialRaw:
    success: bool
    failure_reason: Optional[str]   # one of FAILURE_REASONS or None
    sim_time_s: float
    events: list[dict[str, Any]]    # [{"t": float, "type": "task_start"|"task_success"|"fall"|"timeout"|"out_of_bounds", ...}]
    pose_trace: list[list[float]]   # [[t, x, y, z, yaw], ...] root pose samples
    final_state: dict[str, Any]     # {"robot": [x,y,z,qx,qy,qz,qw,...joints], "objects": {name: [x,y,z,qx,qy,qz,qw]}}
    falls: int = 0
    distance_m: float = 0.0
    path_deviation_m: float = 0.0
    energy_proxy: float = 0.0
    video_path: Optional[str] = None
    timing: dict[str, Any] = field(default_factory=dict)  # wall-clock latency stats; never compared by verify


@dataclass
class TrialRecord:
    run_id: str
    task_id: str
    category: str
    seed: int
    trial_index: int
    success: bool
    failure_reason: Optional[str]
    sim_time_s: float
    wall_time_s: float
    falls: int
    distance_m: float
    path_deviation_m: float
    energy_proxy: float
    state_hash: str
    video_path: Optional[str]
    provisional: bool = True
    conditions: dict[str, Any] = field(default_factory=dict)  # seeded trial difficulty, e.g. curb_height_m
    timing: dict[str, Any] = field(default_factory=dict)      # policy_ms, physics_ms, control_hz, rtf (not deterministic)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def trial_seed(base_seed: int, task_index: int, trial_index: int) -> int:
    """Deterministic per-trial seed. Stable across runs and machines."""
    return (base_seed * 1_000_003 + task_index * 10_007 + trial_index) % (2**31 - 1)
