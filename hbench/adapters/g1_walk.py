"""Unitree G1 walking with Unitree's own pretrained RL locomotion policy, in MuJoCo, on seeded terrain.

Controller: `deploy/pre_train/g1/motion.pt` from unitreerobotics/unitree_rl_gym (BSD-3), run exactly as their
`deploy_mujoco.py` does (same obs layout, gains, scales, 50 Hz policy / 500 Hz PD). We do not train or modify it;
we only choose the velocity command. Controllers: `rl_walk_0.5` and `rl_walk_0.8` (commanded m/s).

Terrain (task.params.terrain): flat | curb | ramp | step_field, all seeded. Optional seeded torso shove while
walking (params.push_N_range). Success: pelvis reaches goal_x_m without falling or leaving the lane.
"""
from __future__ import annotations

import hashlib
import math
import os
import random
import tempfile
from pathlib import Path
from typing import Any

from ..types import StepInfo, TaskConfig, TrialRaw
from .mujoco_g1 import MujocoG1Adapter

REPO = Path(__file__).resolve().parents[2]
RL_GYM = Path(os.environ.get("HBENCH_RL_GYM", REPO / "third_party/unitree_rl_gym"))
SCENE = RL_GYM / "resources/robots/g1_description/scene.xml"
POLICY = RL_GYM / "deploy/pre_train/g1/motion.pt"

KPS = [100, 100, 100, 150, 40, 40] * 2
KDS = [2, 2, 2, 4, 2, 2] * 2
DEFAULT = [-0.1, 0.0, 0.0, 0.3, -0.2, 0.0] * 2
CONTROLLERS = {"rl_walk_0.5": 0.5, "rl_walk_0.8": 0.8}
SIM_DT, DECIM = 0.002, 10
FALL_Z = 0.40


def _terrain_xml(kind: str, p: dict, rng: random.Random) -> tuple[str, dict]:
    """Return worldbody geoms for the terrain and a dict describing what was sampled."""
    mat = 'rgba="0.55 0.45 0.32 1"'
    if kind == "curb":
        lo, hi = p.get("curb_height_m_range", [0.02, 0.08])
        h = rng.uniform(lo, hi)
        x0 = rng.uniform(*p.get("curb_x_m_range", [1.2, 1.8]))
        return (f'<geom name="curb" type="box" size="2.5 1.5 {h/2:.4f}" pos="{x0+2.5:.4f} 0 {h/2:.4f}" {mat}/>',
                {"curb_height_m": round(h, 4), "curb_x_m": round(x0, 4)})
    if kind == "ramp":
        lo, hi = p.get("ramp_deg_range", [3.0, 10.0])
        a = math.radians(rng.uniform(lo, hi))
        L, t, x0 = 3.0, 0.05, 1.0
        cx, cz = x0 + L * math.cos(a) + t * math.sin(a), L * math.sin(a) - t * math.cos(a)
        return (f'<geom name="ramp" type="box" size="{L} 1.5 {t}" pos="{cx:.4f} 0 {cz:.4f}" euler="0 {-a:.5f} 0" {mat}/>',
                {"ramp_deg": round(math.degrees(a), 3)})
    if kind == "step_field":
        hmax = float(p.get("step_max_height_m", 0.05))
        cell = float(p.get("cell_m", 0.4))
        geoms, heights = [], []
        x = 1.0
        while x < 4.0:
            y = -1.0
            while y < 1.0:
                h = rng.uniform(0.0, hmax)
                heights.append(h)
                geoms.append(f'<geom type="box" size="{cell/2:.3f} {cell/2:.3f} {h/2+0.001:.4f}" '
                             f'pos="{x+cell/2:.3f} {y+cell/2:.3f} {h/2+0.001:.4f}" {mat}/>')
                y += cell
            x += cell
        return "".join(geoms), {"step_cells": len(heights), "step_mean_h_m": round(sum(heights) / len(heights), 4)}
    return "", {}


class G1WalkAdapter(MujocoG1Adapter):
    name = "g1_walk"

    def __init__(self, controller: str = "rl_walk_0.5", capture_video: bool = False, video_dir: str | None = None,
                 fps: int = 25, width: int = 480, height: int = 270, **_: Any):
        try:
            import mujoco
            import numpy as np
            import torch
        except ImportError as e:
            raise ImportError("g1_walk needs: uv pip install mujoco torch && bash scripts/fetch_g1.sh") from e
        if controller not in CONTROLLERS:
            raise ValueError(f"g1_walk controller must be one of {sorted(CONTROLLERS)}")
        for f in (SCENE, POLICY):
            if not f.exists():
                raise FileNotFoundError(f"{f} missing; run: bash scripts/fetch_g1.sh")
        torch.set_num_threads(1)
        self.mj, self.np, self.torch = mujoco, np, torch
        self.controller, self.vx = controller, CONTROLLERS[controller]
        self.capture_video, self.video_dir = bool(capture_video), video_dir
        self.fps, self.width, self.height = fps, width, height
        self._renderer = None
        self.kps, self.kds, self.default = (np.array(v, np.float32) for v in (KPS, KDS, DEFAULT))
        self.base_xml = SCENE.read_text()
        self._kwargs = {"controller": controller, "capture_video": capture_video, "video_dir": video_dir,
                        "fps": fps, "width": width, "height": height}

    def info(self) -> dict[str, Any]:
        return {
            "sim": "mujoco", "sim_version": self.mj.__version__, "robot": "unitree_g1 12-dof (unitree_rl_gym)",
            "model_sha256": hashlib.sha256((SCENE.parent / "g1_12dof.xml").read_bytes()).hexdigest(),
            "fixed_dt": SIM_DT * DECIM, "physics_dt": SIM_DT, "torch_version": self.torch.__version__,
            "torch_threads": 1, "enhanced_determinism": "MuJoCo + single-thread torch CPU, same machine",
            "controller": self.controller,
            "controller_checksum": "motion.pt sha256 " + hashlib.sha256(POLICY.read_bytes()).hexdigest()[:16],
            "controller_note": f"Unitree pretrained RL walking policy, commanded vx={self.vx} m/s",
            "adapter_kwargs": dict(self._kwargs),
        }

    def reset(self, task: TaskConfig, seed: int) -> None:
        mj, np = self.mj, self.np
        p = task.params or {}
        self.task, self.seed = task, seed
        rng = random.Random(seed)
        terrain = p.get("terrain", "flat")
        geoms, sampled = _terrain_xml(terrain, p, rng)
        xml = self.base_xml.replace('material="groundplane"/>', 'material="groundplane"/>' + geoms, 1)
        # compile next to the original so <include> and mesh paths resolve
        with tempfile.NamedTemporaryFile("w", suffix=".xml", dir=SCENE.parent, delete=False) as f:
            f.write(xml)
            tmp = f.name
        try:
            self.m = mj.MjModel.from_xml_path(tmp)
        finally:
            os.unlink(tmp)
        self.m.opt.timestep = SIM_DT
        self.d = mj.MjData(self.m)
        if self._renderer is not None:  # terrain changes the model every trial: renderer must follow it
            self._renderer.close()
            self._renderer = None
        self.pelvis = self.m.body("pelvis").id
        self.torso = self.pelvis
        jit = float(p.get("start_jitter_rad", 0.02))
        for i in range(12):
            self.d.qpos[7 + i] += rng.uniform(-jit, jit)
        self.policy = self.torch.jit.load(str(POLICY))  # fresh hidden state every trial
        self.act = np.zeros(12, np.float32)
        self.target = self.default.copy()
        self.obs = np.zeros(47, np.float32)
        self.cmd = np.array([self.vx, 0.0, 0.0], np.float32)
        self.counter = 0
        self.push = None
        if "push_N_range" in p:
            lo, hi = p["push_N_range"]
            onset = rng.uniform(*p.get("push_onset_s_range", [2.0, 4.0]))
            self.push = (1, rng.choice((-1, 1)) * rng.uniform(lo, hi), onset, float(p.get("push_duration_s", 0.1)))
        self.goal_x = float(p.get("goal_x_m", 3.0))
        self.lane = float(p.get("lane_half_width_m", 1.2))
        mj.mj_forward(self.m, self.d)
        self.t, self.energy, self.max_dev = 0.0, 0.0, 0.0
        self.events = [{"t": 0.0, "type": "task_start", "terrain": terrain, **sampled}]
        if self.push:
            self.events.append({"t": round(self.push[2], 4), "type": "push", "force_N": round(self.push[1], 2)})
        self.trace = []
        self._done, self.success, self.reason, self.falls = False, False, None, 0
        self.frames, self._next_frame = [], 0.0
        self._pol_ms, self._phys_ms = [], []

    def _policy_tick(self) -> None:
        np, d = self.np, self.d
        w, x, y, z = d.qpos[3:7]
        ph = (self.counter * SIM_DT) % 0.8 / 0.8
        o = self.obs
        o[:3] = d.qvel[3:6] * 0.25
        o[3:6] = [2 * (-z * x + w * y), -2 * (z * y + w * x), 1 - 2 * (w * w + z * z)]
        o[6:9] = self.cmd * np.array([2.0, 2.0, 0.25], np.float32)
        o[9:21] = d.qpos[7:19] - self.default
        o[21:33] = d.qvel[6:18] * 0.05
        o[33:45] = self.act
        o[45:47] = [math.sin(2 * math.pi * ph), math.cos(2 * math.pi * ph)]
        with self.torch.no_grad():
            self.act = self.policy(self.torch.from_numpy(o).unsqueeze(0)).numpy().squeeze()
        self.target = self.act * 0.25 + self.default

    def step(self) -> StepInfo:
        import time as _t
        mj, m, d = self.mj, self.m, self.d
        t0 = _t.perf_counter()
        for _ in range(DECIM):
            d.ctrl[:] = (self.target - d.qpos[7:19]) * self.kps - d.qvel[6:18] * self.kds
            d.xfrc_applied[self.pelvis, :] = 0
            if self.push and self.push[2] <= self.t < self.push[2] + self.push[3]:
                d.xfrc_applied[self.pelvis, self.push[0]] = self.push[1]
            mj.mj_step(m, d)
            self.counter += 1
            self.t += SIM_DT
            self.energy += float(abs(d.actuator_force @ d.qvel[6:18])) * SIM_DT
        t1 = _t.perf_counter()
        self._policy_tick()
        t2 = _t.perf_counter()
        self._phys_ms.append((t1 - t0) * 1e3)
        self._pol_ms.append((t2 - t1) * 1e3)
        x, y, z = (float(v) for v in d.qpos[:3])
        self.max_dev = max(self.max_dev, abs(y))
        if self.counter % (DECIM * 5) == 0:
            self.trace.append([round(self.t, 4), round(x, 5), round(y, 5), round(z, 4), 0.0])
        if self.capture_video and self.t >= self._next_frame:
            self._grab_frame()
            self._next_frame += 1.0 / self.fps
        evs = []
        if z < FALL_Z:
            self.falls = 1
            self.trace.append([round(self.t, 4), round(x, 5), round(y, 5), round(z, 4), 0.0])
            self._finish(False, "fall"); evs.append("fall")
        elif abs(y) > self.lane:
            self._finish(False, "out_of_bounds"); evs.append("out_of_bounds")
        elif x >= self.goal_x:
            self._finish(True, None); evs.append("task_success")
        elif self.t >= self.task.timeout_s - 1e-9:
            self._finish(False, "timeout"); evs.append("timeout")
        return StepInfo(sim_time_s=self.t, torso_height_m=z, events=evs)

    def result(self) -> TrialRaw:
        raw = super().result()
        raw.distance_m = round(float(self.d.qpos[0]), 4)
        if len(self._pol_ms) > 10:
            w = 5  # drop TorchScript warm-up ticks
            pol, phys = sorted(self._pol_ms[w:]), sorted(self._phys_ms[w:])
            tick = [a + b for a, b in zip(self._pol_ms[w:], self._phys_ms[w:])]
            mean_tick = sum(tick) / len(tick)
            raw.timing = {
                "policy_ms_mean": round(sum(pol) / len(pol), 4), "policy_ms_p99": round(pol[int(0.99 * (len(pol) - 1))], 4),
                "physics_ms_mean": round(sum(phys) / len(phys), 4), "tick_ms_mean": round(mean_tick, 4),
                "control_hz_required": round(1 / (SIM_DT * DECIM), 1), "control_hz_achievable": round(1000 / mean_tick, 1),
                "real_time_factor": round((SIM_DT * DECIM * 1000) / mean_tick, 2), "ticks": len(tick),
            }
        return raw

    @property
    def goal(self) -> float:  # used by the trace SVG
        return self.goal_x
