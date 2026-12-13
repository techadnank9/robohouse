"""Policy inference latency, before and after: PyTorch eager vs ONNX Runtime.

Run with the Kinema venv, from the kinema-modules folder:

    .venv-kinema/bin/python <repo>/scripts/latency.py --run runs/reach \
        --onnx runs/reach/onnx/policy.onnx --out <repo>/docs/latency_reach.json

Both paths take the same raw observation (numpy float32 [1, P]) and return a numpy action, batch size 1,
one CPU thread each. Observations are real ones, collected by rolling the policy out in a single MuJoCo
environment (which also gives the physics step time for the control-rate figure). The two runtimes are
timed in alternating rounds so drift on the machine hits both equally.
"""

from __future__ import annotations

import argparse
import json
import platform
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort
import torch


def stats(ms: np.ndarray) -> dict[str, float]:
    return {
        "calls": int(ms.size),
        "mean_ms": float(ms.mean()),
        "p50_ms": float(np.percentile(ms, 50)),
        "p99_ms": float(np.percentile(ms, 99)),
        "max_ms": float(ms.max()),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--onnx", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--obs", type=int, default=2000, help="distinct observations to collect")
    ap.add_argument("--rounds", type=int, default=5, help="alternating timing rounds over all observations")
    ap.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()

    torch.set_num_threads(1)
    torch.manual_seed(a.seed)
    np.random.seed(a.seed)

    from rlkit.runs import load_run
    from warpsim.backends.mujoco_cpu import MujocoCpuBackend
    from warpsim.vecenv import KinemaVecEnv

    args, task, net, norm = load_run(a.run, device="cpu")
    if task.obs_spec.cameras or task.obs_spec.entities is not None or task.action_spec.discrete:
        raise SystemExit("this script covers state-vector, continuous-action policies only")

    def torch_policy(x: np.ndarray) -> np.ndarray:
        with torch.inference_mode():
            s = norm(torch.from_numpy(x))
            return net(s, s, None, None, None)[0].numpy()

    so = ort.SessionOptions()
    so.intra_op_num_threads = 1
    so.inter_op_num_threads = 1
    sess = ort.InferenceSession(a.onnx, so, providers=["CPUExecutionProvider"])

    def onnx_policy(x: np.ndarray) -> np.ndarray:
        return sess.run(None, {"state": x})[0]

    # Real observations from a single-environment rollout; time the physics step while we are there.
    backend = MujocoCpuBackend(nthread=1)
    env = KinemaVecEnv(task, backend, 1, seed=a.seed, stagger=False)
    obs = env.reset()
    states, step_ms = [], []
    for _ in range(a.obs):
        x = obs["state"].numpy().astype(np.float32, copy=True)
        states.append(x)
        action = torch.from_numpy(torch_policy(x).copy())
        t = time.perf_counter()
        obs, *_ = env.step(action)
        step_ms.append((time.perf_counter() - t) * 1000)
    step = np.array(step_ms)

    for x in states[:300]:  # warm-up, not timed
        torch_policy(x)
        onnx_policy(x)

    times: dict[str, list[float]] = {"pytorch": [], "onnx": []}
    order = [("pytorch", torch_policy), ("onnx", onnx_policy)]
    for r in range(a.rounds):
        for name, fn in order if r % 2 == 0 else order[::-1]:
            for x in states:
                t = time.perf_counter()
                fn(x)
                times[name].append((time.perf_counter() - t) * 1000)

    diff = max(float(np.abs(torch_policy(x) - onnx_policy(x)).max()) for x in states)
    act = max(float(np.abs(torch_policy(x)).max()) for x in states)

    control_dt = float(backend.model.opt.timestep) * task.decimation
    result = {
        "run": a.run,
        "onnx": a.onnx,
        "task_spec": args.get("task_spec"),
        "batch_size": 1,
        "threads": 1,
        "observations": len(states),
        "rounds": a.rounds,
        "required_hz": 1.0 / control_dt,
        "physics_step": stats(step),
        "pytorch": stats(np.array(times["pytorch"])),
        "onnx_runtime": stats(np.array(times["onnx"])),
        "action_max_abs_diff": diff,
        "action_max_abs_value": act,
        "machine": {
            "cpu": platform.processor() or platform.machine(),
            "platform": platform.platform(),
            "python": platform.python_version(),
            "torch": torch.__version__,
            "onnxruntime": ort.__version__,
        },
    }
    for k in ("pytorch", "onnx_runtime"):
        tick = result[k]["mean_ms"] + result["physics_step"]["mean_ms"]
        result[k]["policy_only_hz"] = 1000.0 / result[k]["mean_ms"]
        result[k]["control_loop_hz"] = 1000.0 / tick
    result["speedup_mean"] = result["pytorch"]["mean_ms"] / result["onnx_runtime"]["mean_ms"]
    result["speedup_p99"] = result["pytorch"]["p99_ms"] / result["onnx_runtime"]["p99_ms"]

    Path(a.out).write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
