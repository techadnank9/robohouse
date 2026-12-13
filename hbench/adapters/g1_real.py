"""Physical Unitree G1: Unitree's pretrained walking policy, deployed exactly as unitree_rl_gym/deploy/deploy_real,
wrapped in hbench trials with safety gates. Same control code drives a MuJoCo backend for dry runs.

SAFETY MODEL (read docs/G1_REAL.md before powering the robot)
- Unitree's own procedure is kept: robot hoisted, zero torque until the operator presses START on the Unitree
  remote, 2 s move to the standing pose, policy only after the operator presses A.
- Every trial starts only when the operator presses A. Between trials the robot steps in place (cmd 0).
- SELECT = damping (controlled collapse) and the session ends. B or any joystick input = abort the trial.
- Torso tilt above tilt_limit_deg = damping immediately, session halted; all later trials refuse to move.
- Commanded speed capped at 0.5 m/s, trial length capped at 10 s. Motors are never commanded with the unitree
  backend unless allow_motion=true AND the operator types GO at the terminal.
- close() keeps stepping in place until the operator presses SELECT (re-hoist first), then damping.
Physical trials cannot be re-executed bit-exactly: verify refuses them; compare against the MuJoCo backend instead.
"""
from __future__ import annotations

import hashlib
import math
import os
import time
from pathlib import Path
from typing import Any

from ..types import StepInfo, TaskConfig, TrialRaw

REPO = Path(__file__).resolve().parents[2]
RL_GYM = Path(os.environ.get("HBENCH_RL_GYM", REPO / "third_party/unitree_rl_gym"))
POLICY = RL_GYM / "deploy/pre_train/g1/motion.pt"
SCENE = RL_GYM / "resources/robots/g1_description/scene.xml"

# Unitree deploy_real/configs/g1.yaml (29-motor hg layout; legs 0-11, waist+arms 12-28)
CONTROL_DT = 0.02
LEG_IDX = list(range(12))
ARM_IDX = list(range(12, 29))
KPS = [100, 100, 100, 150, 40, 40, 100, 100, 100, 150, 40, 40]
KDS = [2, 2, 2, 4, 2, 2, 2, 2, 2, 4, 2, 2]
ARM_KPS = [300, 300, 300, 100, 100, 50, 50, 20, 20, 20, 100, 100, 50, 50, 20, 20, 20]
ARM_KDS = [3, 3, 3, 2, 2, 2, 2, 1, 1, 1, 2, 2, 2, 2, 1, 1, 1]
DEFAULT = [-0.1, 0.0, 0.0, 0.3, -0.2, 0.0] * 2
MAX_CMD_X = 0.8
VX_CAP = 0.5
TRIAL_CAP_S = 10.0
KEY = {"start": 2, "select": 3, "A": 8, "B": 9}


def gravity_from_quat(w, x, y, z):
    return (2 * (-z * x + w * y), -2 * (z * y + w * x), 1 - 2 * (w * w + z * z))


def tilt_deg(quat) -> float:
    gz = gravity_from_quat(*quat)[2]
    return math.degrees(math.acos(max(-1.0, min(1.0, -gz))))


# ---------------------------------------------------------------------------------------------------- backends
class SimBackend:
    """MuJoCo G1 12-dof (unitree_rl_gym scene). Remote buttons are pressed automatically."""
    physical = False

    def __init__(self):
        import mujoco
        import numpy as np
        self.mj, self.np = mujoco, np
        self.m = mujoco.MjModel.from_xml_path(str(SCENE))
        self.m.opt.timestep = 0.002
        self.d = mujoco.MjData(self.m)
        self.target = np.array(DEFAULT, np.float32)
        self.kp = np.array(KPS, np.float32)
        self.kd = np.array(KDS, np.float32)
        self.damping = False
        self.auto_buttons: set[str] = set()
        self.hoisted = True   # the real procedure starts hoisted; emulate it until the first trial

    def connect(self):
        self.d.qpos[:] = self.m.qpos0
        self.mj.mj_forward(self.m, self.d)
        self.hoist_pose = self.d.qpos[:7].copy()

    def release_hoist(self):
        self.hoisted = False

    def read(self) -> dict:
        d = self.d
        return {"q": [float(v) for v in d.qpos[7:19]], "dq": [float(v) for v in d.qvel[6:18]],
                "quat": [float(v) for v in d.qpos[3:7]], "gyro": [float(v) for v in d.qvel[3:6]],
                "buttons": {k: (k in self.auto_buttons) for k in KEY}, "sticks": (0.0, 0.0, 0.0),
                "root": [float(v) for v in d.qpos[:3]]}

    def write_legs(self, targets, kps, kds):
        self.target[:] = targets
        self.kp[:] = kps
        self.kd[:] = kds
        self.damping = False

    def hold_arms(self):
        pass  # 12-dof model has no arms

    def zero_torque(self):
        self.kp[:] = 0
        self.kd[:] = 0

    def set_damping(self):
        self.kp[:] = 0
        self.kd[:] = 8
        self.damping = True

    def tick(self):
        np, d = self.np, self.d
        for _ in range(10):
            d.ctrl[:] = (self.target - d.qpos[7:19]) * self.kp - d.qvel[6:18] * self.kd
            self.mj.mj_step(self.m, d)
            if self.hoisted:          # pelvis held by the hoist: base pose fixed, joints free
                d.qpos[:7] = self.hoist_pose
                d.qvel[:6] = 0

    def close(self):
        pass


class UnitreeBackend:
    """Physical G1 over unitree_sdk2py (DDS on the Ethernet interface `net`)."""
    physical = True

    def __init__(self, net: str):
        try:
            from unitree_sdk2py.core.channel import ChannelFactoryInitialize, ChannelPublisher, ChannelSubscriber
            from unitree_sdk2py.idl.default import unitree_hg_msg_dds__LowCmd_, unitree_hg_msg_dds__LowState_
            from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_, LowState_
            from unitree_sdk2py.utils.crc import CRC
        except ImportError as e:
            raise ImportError("physical G1 needs unitree_sdk2py (see docs/G1_REAL.md)") from e
        import struct
        self.struct = struct
        ChannelFactoryInitialize(0, net)
        self.cmd = unitree_hg_msg_dds__LowCmd_()
        self.state = unitree_hg_msg_dds__LowState_()
        self.crc = CRC()
        self.pub = ChannelPublisher("rt/lowcmd", LowCmd_)
        self.pub.Init()
        self.sub = ChannelSubscriber("rt/lowstate", LowState_)
        self.sub.Init(self._on_state, 10)
        self.mode_machine = 0
        self._next = time.perf_counter()

    def _on_state(self, msg):
        self.state = msg
        self.mode_machine = msg.mode_machine

    def connect(self):
        t0 = time.time()
        while self.state.tick == 0:
            if time.time() - t0 > 10:
                raise TimeoutError("no rt/lowstate from the G1 within 10 s: check cable, interface, debug mode")
            time.sleep(CONTROL_DT)
        self.cmd.mode_pr = 0          # PR mode, as Unitree's init_cmd_hg
        self.cmd.mode_machine = self.mode_machine
        for i in range(len(self.cmd.motor_cmd)):
            self.cmd.motor_cmd[i].mode = 1
            self.cmd.motor_cmd[i].q = 0
            self.cmd.motor_cmd[i].qd = 0
            self.cmd.motor_cmd[i].kp = 0
            self.cmd.motor_cmd[i].kd = 0
            self.cmd.motor_cmd[i].tau = 0

    def read(self) -> dict:
        s = self.state
        raw = bytes(s.wireless_remote)
        keys = self.struct.unpack("H", raw[2:4])[0]
        buttons = {k: bool((keys >> i) & 1) for k, i in KEY.items()}
        lx = self.struct.unpack("f", raw[4:8])[0]
        rx = self.struct.unpack("f", raw[8:12])[0]
        ly = self.struct.unpack("f", raw[20:24])[0]
        return {"q": [s.motor_state[i].q for i in LEG_IDX], "dq": [s.motor_state[i].dq for i in LEG_IDX],
                "quat": list(s.imu_state.quaternion), "gyro": list(s.imu_state.gyroscope),
                "buttons": buttons, "sticks": (lx, ly, rx), "root": None}

    def _set(self, idx, q, kp, kd):
        c = self.cmd.motor_cmd[idx]
        c.q, c.qd, c.kp, c.kd, c.tau = float(q), 0.0, float(kp), float(kd), 0.0

    def write_legs(self, targets, kps, kds):
        for j, i in enumerate(LEG_IDX):
            self._set(i, targets[j], kps[j], kds[j])

    def hold_arms(self):
        for j, i in enumerate(ARM_IDX):
            self._set(i, 0.0, ARM_KPS[j], ARM_KDS[j])

    def zero_torque(self):
        for i in range(len(self.cmd.motor_cmd)):
            self._set(i, 0.0, 0.0, 0.0)

    def set_damping(self):
        for i in range(len(self.cmd.motor_cmd)):
            self._set(i, 0.0, 0.0, 8.0)

    def tick(self):
        self.cmd.crc = self.crc.Crc(self.cmd)
        self.pub.Write(self.cmd)
        self._next += CONTROL_DT                    # hold 50 Hz in wall time
        delay = self._next - time.perf_counter()
        if delay > 0:
            time.sleep(delay)
        else:
            self._next = time.perf_counter()

    def release_hoist(self):
        pass  # physical: the operator lowers the hoist by hand

    def close(self):
        self.set_damping()
        self.tick()


# ---------------------------------------------------------------------------------------------------- adapter
class G1RealAdapter:
    name = "g1_real"

    def __init__(self, backend: str = "sim", net: str = "", controller: str = "real_walk_0.3",
                 allow_motion: bool | str = False, tilt_limit_deg: float = 40.0, confirm: bool | str = True, **_: Any):
        import numpy as np
        import torch
        torch.set_num_threads(1)
        self.np, self.torch = np, torch
        self.allow_motion = str(allow_motion).lower() in ("1", "true", "yes")
        self.confirm = str(confirm).lower() in ("1", "true", "yes")
        if backend not in ("sim", "unitree"):
            raise ValueError("backend must be sim or unitree")
        if backend == "unitree" and not self.allow_motion:
            raise PermissionError("refusing to command a physical G1 without --adapter-arg allow_motion=true")
        self.vx = min(VX_CAP, float(controller.rsplit("_", 1)[-1])) if controller.startswith("real_walk_") else 0.3
        self.controller, self.tilt_limit = controller, float(tilt_limit_deg)
        self.backend_name = backend
        self.be = SimBackend() if backend == "sim" else UnitreeBackend(net)
        self.policy = torch.jit.load(str(POLICY))
        self._kwargs = {"backend": backend, "net": net, "controller": controller, "allow_motion": self.allow_motion,
                        "tilt_limit_deg": self.tilt_limit, "confirm": self.confirm}
        self.default = np.array(DEFAULT, np.float32)
        self.act = np.zeros(12, np.float32)
        self.obs = np.zeros(47, np.float32)
        self.counter = 0
        self.session_started = False
        self.halted: str | None = None
        self.log: list[str] = []

    # -- info
    def info(self) -> dict[str, Any]:
        return {"sim": "physical robot" if self.be.physical else "mujoco (g1_real sim backend)",
                "physical": self.be.physical, "robot": "unitree_g1 (physical)" if self.be.physical else "unitree_g1 12-dof (MuJoCo)",
                "fixed_dt": CONTROL_DT, "controller": self.controller,
                "controller_checksum": "motion.pt sha256 " + hashlib.sha256(POLICY.read_bytes()).hexdigest()[:16],
                "controller_note": f"Unitree pretrained walking policy via deploy_real logic, vx cap {VX_CAP} m/s",
                "safety": {"tilt_limit_deg": self.tilt_limit, "vx_cap_mps": VX_CAP, "trial_cap_s": TRIAL_CAP_S,
                           "operator_gates": "START to stand, A per trial, B/stick abort, SELECT damping"},
                "enhanced_determinism": "physical trials are not re-executable; compare to the sim backend" if self.be.physical else "MuJoCo + single-thread torch",
                "adapter_kwargs": dict(self._kwargs)}

    # -- control primitives
    def _policy_tick(self, cmd_vx: float) -> dict:
        np, be = self.np, self.be
        st = be.read()
        t0 = time.perf_counter()
        self.counter += 1
        ph = (self.counter * CONTROL_DT) % 0.8 / 0.8
        o = self.obs
        o[:3] = np.array(st["gyro"], np.float32) * 0.25
        o[3:6] = gravity_from_quat(*st["quat"])
        o[6:9] = np.array([cmd_vx, 0.0, 0.0], np.float32) * np.array([2.0, 2.0, 0.25], np.float32)
        o[9:21] = np.array(st["q"], np.float32) - self.default
        o[21:33] = np.array(st["dq"], np.float32) * 0.05
        o[33:45] = self.act
        o[45:47] = [math.sin(2 * math.pi * ph), math.cos(2 * math.pi * ph)]
        with self.torch.no_grad():
            self.act = self.policy(self.torch.from_numpy(o).unsqueeze(0)).numpy().squeeze()
        self._pol_ms.append((time.perf_counter() - t0) * 1e3)
        be.write_legs(self.act * 0.25 + self.default, KPS, KDS)
        be.hold_arms()
        tick0 = time.perf_counter()
        be.tick()
        self._tick_ms.append((time.perf_counter() - tick0) * 1e3)
        return st

    def _halt(self, reason: str):
        self.be.set_damping()
        self.be.tick()
        self.halted = reason
        print(f"[g1_real] DAMPING: {reason}. Session halted; no further motion.", flush=True)

    def _wait_button(self, key: str, what: str, hold_policy: bool):
        if not self.be.physical:
            self.be.auto_buttons = {key}
        else:
            print(f"[g1_real] {what}: press {key} on the Unitree remote (SELECT = damping).", flush=True)
        while True:
            st = self.be.read()
            if st["buttons"].get("select"):
                self._halt("operator pressed SELECT")
                raise RuntimeError("operator stopped the session")
            if st["buttons"].get(key):
                break
            if hold_policy:
                self._policy_tick(0.0)
            else:
                self.be.zero_torque()
                self.be.tick()
        self.be.auto_buttons = set()

    def _start_session(self):
        self._pol_ms, self._tick_ms = [], []
        self.be.connect()
        if self.be.physical and self.confirm:
            print("[g1_real] Robot must be HOISTED, area clear, operator holding the remote and e-stop.")
            if input("[g1_real] Type GO to enable the motors: ").strip() != "GO":
                raise PermissionError("operator did not confirm")
        self._wait_button("start", "Zero torque. Check the robot is hoisted", hold_policy=False)
        st = self.be.read()                                   # 2 s ramp to the standing pose (Unitree's move_to_default_pos)
        q0 = self.np.array(st["q"], self.np.float32)
        for i in range(int(2 / CONTROL_DT)):
            a = i / int(2 / CONTROL_DT)
            self.be.write_legs(q0 * (1 - a) + self.default * a, KPS, KDS)
            self.be.hold_arms()
            self.be.tick()
        self.session_started = True
        print("[g1_real] Standing pose reached. Lower the hoist until the feet touch the ground.", flush=True)

    # -- SimAdapter interface
    def reset(self, task: TaskConfig, seed: int) -> None:
        if self.halted:
            raise RuntimeError(f"session halted earlier ({self.halted}); restart the procedure")
        if not self.session_started:
            self._start_session()
        p = task.params or {}
        self.task = task
        self.cmd_vx = min(VX_CAP, float(p.get("cmd_vx_mps", self.vx)))
        self.duration = min(TRIAL_CAP_S, float(p.get("duration_s", task.timeout_s)))
        self._pol_ms, self._tick_ms = [], []
        self._wait_button("A", f"Trial {task.id} seed {seed}: walk {self.cmd_vx:.2f} m/s for {self.duration:.0f} s", hold_policy=True)
        self.be.release_hoist()
        self.t, self._done, self.success, self.reason = 0.0, False, False, None
        self.max_tilt, self.trace = 0.0, []
        self.events = [{"t": 0.0, "type": "task_start", "cmd_vx_mps": self.cmd_vx, "duration_s": self.duration,
                        "backend": self.backend_name}]
        st = self.be.read()
        self.start_root = st["root"]

    def step(self) -> StepInfo:
        st = self._policy_tick(self.cmd_vx)
        self.t += CONTROL_DT
        tilt = tilt_deg(st["quat"])
        self.max_tilt = max(self.max_tilt, tilt)
        if round(self.t / CONTROL_DT) % 5 == 0:
            r = st["root"] or [0.0, 0.0, 0.0]
            self.trace.append([round(self.t, 3), round(r[0], 4), round(r[1], 4), round(r[2], 4), round(tilt, 2)])
        evs = []
        lx, ly, rx = st["sticks"]
        if tilt > self.tilt_limit:
            self._halt(f"torso tilt {tilt:.0f} deg > {self.tilt_limit:.0f}")
            self._finish(False, "fall", evs)
        elif st["buttons"].get("select"):
            self._halt("operator pressed SELECT")
            self._finish(False, "task_failed", evs, "operator_stop")
        elif st["buttons"].get("B") or max(abs(lx), abs(ly), abs(rx)) > 0.3:
            self._finish(False, "task_failed", evs, "operator_abort")
        elif self.t >= self.duration - 1e-9:
            self._finish(True, None, evs)
        return StepInfo(sim_time_s=self.t, torso_height_m=0.0, events=evs)

    def _finish(self, ok, reason, evs, detail=None):
        self._done, self.success, self.reason = True, ok, reason
        self.events.append({"t": round(self.t, 3), "type": "task_success" if ok else (detail or reason),
                            "max_tilt_deg": round(self.max_tilt, 2)})
        evs.append(self.events[-1]["type"])

    def done(self) -> bool:
        return self._done

    def result(self) -> TrialRaw:
        st = self.be.read()
        dist = None
        if st["root"] and self.start_root:
            dist = round(st["root"][0] - self.start_root[0], 4)
        pol = sorted(self._pol_ms[5:]) or [0.0]
        tick = self._tick_ms[5:] or [0.0]
        return TrialRaw(
            success=self.success, failure_reason=self.reason, sim_time_s=round(self.t, 4), events=self.events,
            pose_trace=self.trace, final_state={"robot": [round(v, 3) for v in st["q"]], "objects": {}},
            falls=int(self.reason == "fall"), distance_m=dist if dist is not None else 0.0,
            path_deviation_m=0.0, energy_proxy=0.0,
            timing={"policy_ms_mean": round(sum(pol) / len(pol), 4), "policy_ms_p99": round(pol[int(0.99 * (len(pol) - 1))], 4),
                    "physics_ms_mean": round(sum(tick) / len(tick), 4), "control_hz_required": 50.0,
                    "control_hz_achievable": round(1000 / max(1e-6, sum(pol) / len(pol) + (0 if self.be.physical else sum(tick) / len(tick))), 1),
                    "real_time_factor": 1.0 if self.be.physical else round(20 / max(1e-6, sum(pol) / len(pol) + sum(tick) / len(tick)), 2),
                    "max_tilt_deg": round(self.max_tilt, 2)})

    def close(self) -> None:
        if self.session_started and not self.halted:
            try:
                self._wait_button("select", "Run finished. RE-HOIST the robot, then", hold_policy=True)
            except RuntimeError:
                pass  # SELECT already put it into damping
        self.be.close()
