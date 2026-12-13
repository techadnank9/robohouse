"""Real-physics backend: Unitree G1 humanoid in MuJoCo (model from google-deepmind/mujoco_menagerie).

A second, independent sim behind the same SimAdapter interface. Proves the runner, verify and scorecard on a
genuine physics engine on any laptop, with per-trial MP4 video. The controller is a fixed posture hold on the
G1's built-in position actuators (no training): `hold_stiff` (stock gains) or `hold_soft` (40% gains).

Tasks (by task.id or params.kind): stand_still, push_recovery (params.push_axis x|y), slope_stand.
All randomness comes from the trial seed: start joint jitter, push magnitude, direction and timing, slope.
"""
from __future__ import annotations

import hashlib
import math
import os
import random
import shutil
import subprocess
from pathlib import Path
from typing import Any

from ..types import StepInfo, TaskConfig, TrialRaw

REPO = Path(__file__).resolve().parents[2]
DEFAULT_XML = REPO / "third_party/mujoco_menagerie/unitree_g1/scene.xml"
CONTROLLERS = {"hold_stiff": 1.0, "hold_soft": 0.4}
CONTROL_DT = 0.02          # one adapter step = one control tick
FALL_PELVIS_Z = 0.45       # provisional: pelvis below 0.45 m (nominal 0.79 m) = fall


class MujocoG1Adapter:
    name = "mujoco_g1"

    def __init__(self, controller: str = "hold_stiff", model_path: str | None = None,
                 capture_video: bool = False, video_dir: str | None = None, fps: int = 25,
                 width: int = 480, height: int = 270, **_: Any):
        try:
            import mujoco  # noqa: F401
        except ImportError as e:
            raise ImportError("MuJoCo backend needs: uv pip install mujoco && bash scripts/fetch_g1.sh") from e
        import mujoco
        if controller not in CONTROLLERS:
            raise ValueError(f"mujoco_g1 controller must be one of {sorted(CONTROLLERS)}")
        self.mj = mujoco
        self.controller = controller
        self.model_path = Path(model_path or os.environ.get("HBENCH_G1_XML", DEFAULT_XML))
        if not self.model_path.exists():
            raise FileNotFoundError(f"{self.model_path} missing; run: bash scripts/fetch_g1.sh")
        self.m = mujoco.MjModel.from_xml_path(str(self.model_path))
        self.d = mujoco.MjData(self.m)
        self.substeps = max(1, round(CONTROL_DT / self.m.opt.timestep))
        self.pelvis = self.m.body("pelvis").id
        self.torso = self.m.body("torso_link").id
        self.kp0 = self.m.actuator_gainprm[:, 0].copy()
        self.capture_video, self.video_dir = bool(capture_video), video_dir
        self.fps, self.width, self.height = fps, width, height
        self._renderer = None
        self._kwargs = {"controller": controller, "model_path": model_path, "capture_video": capture_video,
                        "video_dir": video_dir, "fps": fps, "width": width, "height": height}

    # ---- manifest -------------------------------------------------------------------------------
    def info(self) -> dict[str, Any]:
        h = hashlib.sha256()
        for f in sorted(self.model_path.parent.glob("*.xml")):
            h.update(f.read_bytes())
        return {
            "sim": "mujoco", "sim_version": self.mj.__version__, "robot": "unitree_g1 (mujoco_menagerie)",
            "model_sha256": h.hexdigest(), "fixed_dt": CONTROL_DT, "physics_dt": float(self.m.opt.timestep),
            "solver_iterations": int(self.m.opt.iterations), "integrator": int(self.m.opt.integrator),
            "enhanced_determinism": "MuJoCo is deterministic for the same binary on the same machine",
            "controller": self.controller, "controller_checksum": f"posture-hold kp_scale={CONTROLLERS[self.controller]}",
            "adapter_kwargs": dict(self._kwargs),
        }

    # ---- trial ----------------------------------------------------------------------------------
    def reset(self, task: TaskConfig, seed: int) -> None:
        mj, m, d = self.mj, self.m, self.d
        p = task.params or {}
        self.task = task
        self.seed = seed
        self.kind = p.get("kind") or ("push_recovery" if task.id.startswith("push") else
                                      "slope_stand" if "slope" in task.id or "ramp" in task.id else "stand_still")
        rng = random.Random(seed)
        mj.mj_resetDataKeyframe(m, d, 0)
        s = CONTROLLERS[self.controller]
        m.actuator_gainprm[:, 0] = self.kp0 * s
        m.actuator_biasprm[:, 1] = -self.kp0 * s
        target = d.qpos[7:7 + m.nu].copy()
        jit = math.radians(float(p.get("start_jitter_deg", 1.0)))
        for i in range(m.nu):
            d.qpos[7 + i] += rng.uniform(-jit, jit)
        d.ctrl[:] = target
        # slope: tilt gravity (equivalent to standing on a pitch/roll ramp)
        g = 9.81
        self.slope_deg = 0.0
        if self.kind == "slope_stand":
            lo, hi = p.get("slope_deg_range", [0.0, 6.0])
            self.slope_deg = rng.uniform(lo, hi)
            az = rng.uniform(0, 2 * math.pi)
            a = math.radians(self.slope_deg)
            m.opt.gravity[:] = [g * math.sin(a) * math.cos(az), g * math.sin(a) * math.sin(az), -g * math.cos(a)]
        else:
            m.opt.gravity[:] = [0, 0, -g]
        # push: seeded magnitude, sign and onset
        self.push = None
        if self.kind == "push_recovery":
            lo, hi = p.get("push_N_range", [100.0, 200.0])
            axis = 0 if p.get("push_axis", "y") == "x" else 1
            onset = rng.uniform(*p.get("push_onset_s_range", [1.5, 2.5]))
            self.push = (axis, rng.choice((-1, 1)) * rng.uniform(lo, hi), onset, float(p.get("push_duration_s", 0.1)))
        mj.mj_forward(m, d)
        self.start_xy = d.xpos[self.pelvis, :2].copy()
        self.t = 0.0
        self.energy = 0.0
        self.max_dev = 0.0
        self.events = [{"t": 0.0, "type": "task_start", "slope_deg": round(self.slope_deg, 3)}]
        if self.push:
            self.events.append({"t": round(self.push[2], 4), "type": "push", "axis": "xy"[self.push[0]],
                                "force_N": round(self.push[1], 2)})
        self.trace: list[list[float]] = []
        self._done, self.success, self.reason, self.falls = False, False, None, 0
        self.hold_s = float(p.get("hold_s", task.timeout_s))
        self.frames: list[bytes] = []
        self._next_frame = 0.0

    def step(self) -> StepInfo:
        mj, m, d = self.mj, self.m, self.d
        for _ in range(self.substeps):
            d.xfrc_applied[self.torso, :] = 0
            if self.push and self.push[2] <= self.t < self.push[2] + self.push[3]:
                d.xfrc_applied[self.torso, self.push[0]] = self.push[1]
            mj.mj_step(m, d)
            self.t += m.opt.timestep
            self.energy += float(abs(d.actuator_force @ d.qvel[6:6 + m.nu])) * m.opt.timestep
        z = float(d.xpos[self.pelvis, 2])
        x, y = (float(v) for v in d.xpos[self.pelvis, :2])
        self.max_dev = max(self.max_dev, math.hypot(x - self.start_xy[0], y - self.start_xy[1]))
        if round(self.t / CONTROL_DT) % 5 == 0:
            self.trace.append([round(self.t, 4), round(x, 5), round(y, 5), round(z, 4), 0.0])
        if self.capture_video and self.t >= self._next_frame:
            self._grab_frame()
            self._next_frame += 1.0 / self.fps
        evs = []
        if z < FALL_PELVIS_Z:
            self.falls = 1
            self._finish(False, "fall"); evs.append("fall")
            self.trace.append([round(self.t, 4), round(x, 5), round(y, 5), round(z, 4), 0.0])
        elif self.t >= self.hold_s - 1e-9:
            self._finish(True, None); evs.append("task_success")
        return StepInfo(sim_time_s=self.t, torso_height_m=z, events=evs)

    def _finish(self, ok: bool, reason: str | None) -> None:
        self._done, self.success, self.reason = True, ok, reason
        self.events.append({"t": round(self.t, 4), "type": "task_success" if ok else reason})

    def done(self) -> bool:
        return self._done

    def result(self) -> TrialRaw:
        d = self.d
        video = self._write_video() if self.capture_video else None
        return TrialRaw(
            success=self.success, failure_reason=self.reason, sim_time_s=round(self.t, 6), events=self.events,
            pose_trace=self.trace,
            final_state={"robot": [float(v) for v in d.qpos], "objects": {}},
            falls=self.falls, distance_m=0.0, path_deviation_m=round(self.max_dev, 4),
            energy_proxy=round(self.energy, 4), video_path=video,
        )

    # ---- video ----------------------------------------------------------------------------------
    def _grab_frame(self) -> None:
        mj = self.mj
        if self._renderer is None:
            self._renderer = mj.Renderer(self.m, self.height, self.width)
            self._cam = mj.MjvCamera()
            self._cam.type = mj.mjtCamera.mjCAMERA_TRACKING
            self._cam.trackbodyid = self.pelvis
            self._cam.distance, self._cam.elevation, self._cam.azimuth = 3.0, -15.0, 120.0
        self._renderer.update_scene(self.d, camera=self._cam)
        self.frames.append(self._renderer.render().tobytes())

    def _write_video(self) -> str | None:
        if not self.frames or not self.video_dir or not shutil.which("ffmpeg"):
            return None
        out_dir = Path(self.video_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        name = f"{self.task.id}_seed{self.seed}.mp4"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
               "-s", f"{self.width}x{self.height}", "-r", str(self.fps), "-i", "-",
               "-c:v", "libx264", "-pix_fmt", "yuv420p", str(out_dir / name)]
        subprocess.run(cmd, input=b"".join(self.frames), check=True, timeout=120)
        self.frames = []
        return f"videos/{name}"

    def close(self) -> None:
        if self._renderer is not None:
            self._renderer.close()
            self._renderer = None
