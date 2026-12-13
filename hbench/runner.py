"""Trial loop: timeouts, crash isolation, resume. Never touches joint commands."""
from __future__ import annotations

import json
import shutil
import sys
import time
from datetime import datetime
from pathlib import Path
from typing import Callable, Iterable, Optional

from .manifest import build_manifest, now_iso
from .metrics import crash_record, to_record
from .types import SuiteConfig, TaskConfig, TrialRecord, trial_seed

WALL_SLACK = 3.0      # wall-clock budget = timeout_s * WALL_SLACK + 30 s, guards hung sims
MAX_STEPS_SLACK = 1.5


def make_run_id(suite: SuiteConfig, adapter_name: str, controller: str | None = None,
                out_dir: Path | None = None) -> str:
    tag = f"{adapter_name}-{controller}" if controller else adapter_name
    base = f"{suite.suite}-{tag}-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    rid, n = base, 1
    while out_dir is not None and (out_dir / rid).exists():
        n += 1
        rid = f"{base}-{n}"
    return rid


def run_trial(adapter, task: TaskConfig, seed: int, trial_index: int, run_id: str,
              dt: float = 0.02, video_dir: Optional[Path] = None) -> TrialRecord:
    """Run one trial. Never raises: any adapter error becomes a 'crash' failure."""
    t0 = time.perf_counter()
    try:
        adapter.reset(task, seed)
        wall_budget = task.timeout_s * WALL_SLACK + 30
        max_steps = int(task.timeout_s / dt * MAX_STEPS_SLACK) + 10
        steps = 0
        while not adapter.done():
            adapter.step()
            steps += 1
            if steps > max_steps:
                raise TimeoutError(f"adapter never finished after {steps} steps")
            if time.perf_counter() - t0 > wall_budget:
                raise TimeoutError(f"wall clock budget {wall_budget:.0f}s exceeded")
        raw = adapter.result()
        if video_dir is not None and not raw.video_path and raw.pose_trace:
            try:
                from .trace_viz import write_trace
                goal = getattr(adapter, "goal", None) if task.category != "manipulation" else None
                raw.video_path = write_trace(Path(video_dir), task.id, trial_index, raw, goal)
            except Exception:
                pass  # a visual is never worth failing a trial over
        return to_record(raw, run_id=run_id, task=task, seed=seed, trial_index=trial_index,
                         wall_time_s=time.perf_counter() - t0)
    except KeyboardInterrupt:
        raise
    except BaseException as e:  # noqa: BLE001 - crash isolation is the point
        return crash_record(run_id=run_id, task=task, seed=seed, trial_index=trial_index,
                            wall_time_s=time.perf_counter() - t0, error=f"{type(e).__name__}: {e}")


def plan(suite: SuiteConfig, only: Optional[Iterable[str]] = None) -> list[tuple[int, TaskConfig, int, int]]:
    only_set = set(only) if only else None
    out = []
    for ti, task in enumerate(suite.tasks):
        if only_set and task.id not in only_set:
            continue
        for k in range(suite.trials_per_task):
            out.append((ti, task, k, trial_seed(suite.base_seed, ti, k)))
    return out


_W: dict = {}


def _worker_init(adapter_name: str, kwargs: dict, video_dir: Optional[str]) -> None:
    from .adapters import get_adapter
    a = get_adapter(adapter_name, **kwargs)
    if video_dir and getattr(a, "capture_video", False) and not getattr(a, "video_dir", None):
        a.video_dir = video_dir
    _W["adapter"] = a


def _worker_trial(args) -> dict:
    task, seed, k, run_id, dt, video_dir = args
    return run_trial(_W["adapter"], task, seed, k, run_id, dt=dt,
                     video_dir=Path(video_dir) if video_dir else None).to_dict()


def read_trials(run_dir: Path) -> list[dict]:
    p = Path(run_dir) / "trials.jsonl"
    if not p.exists():
        return []
    out = []
    for line in p.read_text().splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                pass  # torn last line from a killed run; it will be redone
    return out


def run_suite(suite: SuiteConfig, adapter, out_dir: str | Path, adapter_name: str,
              resume_run_id: Optional[str] = None, only: Optional[Iterable[str]] = None,
              command: Optional[list[str]] = None,
              progress: Optional[Callable[[TrialRecord, int, int], None]] = None,
              workers: int = 1) -> Path:
    out_dir = Path(out_dir)
    run_id = resume_run_id or make_run_id(suite, adapter_name, (adapter.info() or {}).get('controller'), out_dir)
    run_dir = out_dir / run_id
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "videos").mkdir(exist_ok=True)
    manifest_path = run_dir / "manifest.json"
    if resume_run_id and manifest_path.exists():
        manifest = json.loads(manifest_path.read_text())
        if manifest["suite"]["sha256"] != suite.sha256:
            raise SystemExit(f"suite file changed since run {run_id} started; refusing to resume")
    else:
        manifest = build_manifest(run_id=run_id, suite=suite, adapter_name=adapter_name,
                                  adapter_info=adapter.info(), command=command or sys.argv,
                                  started_at=now_iso())
        if suite.path:
            shutil.copyfile(suite.path, run_dir / "suite.yaml")
    manifest_path.write_text(json.dumps(manifest, indent=2))

    if getattr(adapter, "capture_video", False) and not getattr(adapter, "video_dir", None):
        adapter.video_dir = str(run_dir / "videos")
    done = {(r["task_id"], r["trial_index"]) for r in read_trials(run_dir)}
    todo = [p for p in plan(suite, only) if (p[1].id, p[2]) not in done]
    total = len(todo)
    dt = float(manifest.get("physics", {}).get("fixed_dt") or suite.fixed_dt)
    t_start = time.perf_counter()
    with open(run_dir / "trials.jsonl", "a") as f:
        if workers > 1 and todo:
            # Each worker builds its own adapter from the manifest kwargs; trials are independent and seeded,
            # so results are identical to a serial run (verify compares state hashes, not order).
            import multiprocessing as mp
            import os
            for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                      "NUMEXPR_NUM_THREADS"):
                os.environ.setdefault(v, "1")  # one thread per worker: no oversubscription
            from concurrent.futures import ProcessPoolExecutor, as_completed
            kwargs = dict((adapter.info() or {}).get("adapter_kwargs") or {})
            vdir = str(run_dir / "videos")
            jobs = [(task, seed, k, run_id, dt, vdir) for (_ti, task, k, seed) in todo]
            with ProcessPoolExecutor(max_workers=workers, mp_context=mp.get_context("spawn"),
                                     initializer=_worker_init, initargs=(adapter_name, kwargs, vdir)) as ex:
                futs = [ex.submit(_worker_trial, j) for j in jobs]
                for i, fut in enumerate(as_completed(futs), 1):
                    d = fut.result()
                    f.write(json.dumps(d) + "\n")
                    f.flush()
                    if progress:
                        progress(TrialRecord(**d), i, total)
        else:
            for i, (_ti, task, k, seed) in enumerate(todo, 1):
                rec = run_trial(adapter, task, seed, k, run_id, dt=dt, video_dir=run_dir / "videos")
                f.write(json.dumps(rec.to_dict()) + "\n")
                f.flush()
                if progress:
                    progress(rec, i, total)
    manifest["throughput"] = {"workers": workers, "trials": total,
                              "wall_s": round(time.perf_counter() - t_start, 3),
                              "trials_per_s": round(total / max(time.perf_counter() - t_start, 1e-9), 3)}
    manifest["ended_at"] = now_iso()
    manifest_path.write_text(json.dumps(manifest, indent=2))
    return run_dir
