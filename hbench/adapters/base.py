from __future__ import annotations

from typing import Any, Protocol

from ..types import StepInfo, TaskConfig, TrialRaw


class SimAdapter(Protocol):
    name: str

    def reset(self, task: TaskConfig, seed: int) -> None: ...
    def step(self) -> StepInfo: ...          # advances one fixed physics step
    def done(self) -> bool: ...
    def result(self) -> TrialRaw: ...        # success flag, sim time, event log, pose trace
    def close(self) -> None: ...
    def info(self) -> dict[str, Any]: ...    # for manifest: sim version, build hash, physics settings, controller checksum
