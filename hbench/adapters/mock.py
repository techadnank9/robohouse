"""Deterministic fake humanoid sim.

Not a physics engine: a seeded stochastic model of a humanoid attempting each task, so the whole pipeline
(run, resume, stats, report, verify, compare) is testable without Unity. Same (task, seed, controller) ->
bit-identical result. `drift=True` injects wall-clock noise so `verify` has something to catch in demos.
"""
from __future__ import annotations

import math
import random
import time
from typing import Any

from ..types import StepInfo, TaskConfig, TrialRaw

# per-second fall hazard, nominal speed (m/s or progress/s), goal (m or progress units), fumble rate
PROFILES: dict[str, dict[str, float]] = {
    "walk_flat":       dict(hazard=0.008, speed=0.80, goal=5.0, fumble=0.0),
    "ramp_traverse":   dict(hazard=0.030, speed=0.55, goal=4.0, fumble=0.0),
    "curb_step":       dict(hazard=0.045, speed=0.50, goal=3.0, fumble=0.0),
    "step_field":      dict(hazard=0.070, speed=0.35, goal=3.0, fumble=0.0),
    "stairs":          dict(hazard=0.090, speed=0.30, goal=3.0, fumble=0.0),
    "go_through_door": dict(hazard=0.025, speed=0.30, goal=3.0, fumble=0.04),
    "move_tote":       dict(hazard=0.035, speed=0.35, goal=4.0, fumble=0.05),
    "press_buttons":   dict(hazard=0.004, speed=0.25, goal=1.0, fumble=0.03),
    "turn_valve":      dict(hazard=0.006, speed=0.15, goal=1.0, fumble=0.06),
    "open_drawer":     dict(hazard=0.008, speed=0.20, goal=1.0, fumble=0.08),
}
CATEGORY_DEFAULT = {
    "mobility": dict(hazard=0.03, speed=0.5, goal=4.0, fumble=0.0),
    "manipulation": dict(hazard=0.006, speed=0.2, goal=1.0, fumble=0.05),
    "loco_manipulation": dict(hazard=0.03, speed=0.33, goal=3.5, fumble=0.05),
}
# controllers trade speed against stability, so `compare` has a real story
CONTROLLERS = {
    "baseline": dict(speed=1.0, hazard=1.0, fumble=1.0),
    "cautious": dict(speed=0.7, hazard=0.25, fumble=0.5),
    "aggressive": dict(speed=1.45, hazard=1.9, fumble=1.4),
}


class MockAdapter:
    name = "mock"

    def __init__(self, controller: str = "baseline", dt: float = 0.02, drift: bool | str = False,
                 crash_task: str | None = None, **_: Any):
        if controller not in CONTROLLERS:
            raise ValueError(f"mock controller must be one of {sorted(CONTROLLERS)}")
        self.controller = controller
        self.dt = float(dt)
        self.drift = str(drift).lower() in ("1", "true", "yes")
        self.crash_task = crash_task
        self._task: TaskConfig | None = None

    def info(self) -> dict[str, Any]:
        return {
            "sim": "hbench-mock", "sim_version": "1", "fixed_dt": self.dt,
            "controller": self.controller, "controller_checksum": f"mock-{self.controller}-v1",
            "robot": "mock-humanoid", "deterministic": not self.drift,
            "adapter_kwargs": {"controller": self.controller, "dt": self.dt, "drift": self.drift,
                               "crash_task": self.crash_task},
        }

    def reset(self, task: TaskConfig, seed: int) -> None:
        self._task = task
        if self.crash_task and task.id == self.crash_task:
            raise RuntimeError(f"injected crash for task {task.id}")
        mix = seed
        if self.drift:  # nondeterministic: perturb by wall clock
            mix ^= time.perf_counter_ns() & 0xFF
        self.rng = random.Random(mix)
        prof = dict(PROFILES.get(task.id, CATEGORY_DEFAULT[task.category]))
        c = CONTROLLERS[self.controller]
        p = task.params or {}
        self.goal = float(p.get("goal_distance_m", prof["goal"]))
        self.speed = prof["speed"] * c["speed"] * self.rng.uniform(0.85, 1.15)
        self.hazard = prof["hazard"] * c["hazard"]
        self.fumble = prof["fumble"] * c["fumble"]
        jitter_cm = float(p.get("start_jitter_cm", 5.0))
        jitter_deg = float(p.get("start_jitter_deg", 5.0))
        self.x = self.rng.uniform(-jitter_cm, jitter_cm) / 100
        self.y = self.rng.uniform(-jitter_cm, jitter_cm) / 100
        self.yaw = math.radians(self.rng.uniform(-jitter_deg, jitter_deg))
        self.progress = 0.0
        self.t = 0.0
        self.energy = 0.0
        self.max_dev = 0.0
        self.events: list[dict[str, Any]] = [{"t": 0.0, "type": "task_start"}]
        self.trace: list[list[float]] = []
        self.falls = 0
        self._done = False
        self.success = False
        self.reason: str | None = None
        self.bounds = float(p.get("out_of_bounds_m", 1.5))

    def step(self) -> StepInfo:
        assert self._task is not None
        dt, r = self.dt, self.rng
        self.t += dt
        v = self.speed * (1 + r.gauss(0, 0.05))
        self.progress += max(v, 0) * dt
        self.yaw += r.gauss(0, 0.01) - 0.05 * self.yaw * dt
        self.y += math.sin(self.yaw) * max(v, 0) * dt
        self.x = self.progress if self._task.category != "manipulation" else self.x
        self.max_dev = max(self.max_dev, abs(self.y))
        self.energy += (v * v + 0.3) * dt
        torso = 0.95 + r.gauss(0, 0.005)
        if round(self.t / dt) % 5 == 0:
            self.trace.append([round(self.t, 4), round(self.x, 5), round(self.y, 5), round(torso, 4), round(self.yaw, 5)])
        evs: list[str] = []
        if r.random() < self.hazard * dt:
            self._finish(False, "fall"); self.falls += 1; torso = 0.25; evs.append("fall")
            self.trace.append([round(self.t, 4), round(self.x, 5), round(self.y, 5), torso, round(self.yaw, 5)])
        elif abs(self.y) > self.bounds:
            self._finish(False, "out_of_bounds"); evs.append("out_of_bounds")
        elif self.progress >= self.goal:
            if r.random() < self.fumble:
                self.progress = self.goal * 0.6  # fumbled the grasp/push, retry
            else:
                self._finish(True, None); evs.append("task_success")
        elif self.t >= self._task.timeout_s:
            self._finish(False, "timeout"); evs.append("timeout")
        return StepInfo(sim_time_s=self.t, torso_height_m=torso, events=evs)

    def _finish(self, ok: bool, reason: str | None) -> None:
        self._done, self.success, self.reason = True, ok, reason
        self.events.append({"t": round(self.t, 4), "type": "task_success" if ok else reason})

    def done(self) -> bool:
        return self._done

    def result(self) -> TrialRaw:
        final = {"robot": [self.x, self.y, 0.95 if self.reason != "fall" else 0.25, self.yaw],
                 "objects": {"target": [self.goal, 0.0, 0.0]} if self._task and self._task.category != "mobility" else {}}
        return TrialRaw(
            success=self.success, failure_reason=self.reason, sim_time_s=round(self.t, 6),
            events=self.events, pose_trace=self.trace, final_state=final, falls=self.falls,
            distance_m=round(self.progress if self._task.category != "manipulation" else 0.0, 4),
            path_deviation_m=round(self.max_dev, 4), energy_proxy=round(self.energy, 4),
        )

    def close(self) -> None:
        pass
