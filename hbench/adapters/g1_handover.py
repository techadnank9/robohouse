"""Scripted drink hand-over on the Unitree G1: pick a drink from a marked spot, hold it out, release it to a person.

NOT a learned policy. Right-arm waypoints come from inverse kinematics (hbench/handover_plan.py) and are played
back slowly. On the real robot ONLY the arm is commanded, through Unitree's rt/arm_sdk (the stock controller
keeps the robot standing; we never command the legs). Optional Dex3 grip through rt/dex3/right/cmd.

SAFETY (docs/G1_HANDOVER.md): robot standing under its stock controller, organizer present, light closed bottle.
- Each trial starts only on operator A. The person reaches for the drink only when the arm has stopped at the
  hand-over point; the operator presses A when the person holds it, and only then does the hand open.
- B aborts: arm retracts slowly and arm_sdk is released. SELECT releases arm_sdk at once (stock controller
  takes the arm back). Joint speed capped (default 0.5 rad/s), arm gains from Unitree's arm example (kp 60, kd 1.5).
- Hardware needs allow_motion=true and a typed GO. Success is scored by the operator on the remote: X = handed
  over, Y = failed (no automatic grasp sensing).
"""
from __future__ import annotations

import time
from typing import Any

from ..handover_plan import MODEL, RIGHT_ARM, RIGHT_ARM_MOTORS, HandoverSpec, plan
from ..types import StepInfo, TaskConfig, TrialRaw

DT = 0.02
KP, KD = 60.0, 1.5
WEIGHT_SLOT = 29           # motor_cmd[29].q = arm_sdk weight (Unitree convention)
KEYS = {"start": 2, "select": 3, "A": 8, "B": 9, "X": 10, "Y": 11}
DEX3_OPEN = [0.0] * 7
DEX3_CLOSE = [0.0, 0.6, 1.0, -1.0, -1.2, -1.0, -1.2]   # PROVISIONAL: check direction on the real hand first


class _SimArm:
    physical = False

    def __init__(self):
        import mujoco
        self.mj = mujoco
        self.m = mujoco.MjModel.from_xml_path(str(MODEL))
        self.d = mujoco.MjData(self.m)
        mujoco.mj_resetDataKeyframe(self.m, self.d, 0)
        mujoco.mj_forward(self.m, self.d)
        self.base = self.d.qpos[:7].copy()
        self.adr = [self.m.jnt_qposadr[self.m.joint(n).id] for n in RIGHT_ARM]
        self.vadr = [self.m.jnt_dofadr[self.m.joint(n).id] for n in RIGHT_ARM]
        self.act = [i for i in range(self.m.nu) if self.m.actuator(i).name in RIGHT_ARM]
        for i in range(self.m.nu):            # every other actuator holds its keyframe joint angle
            j = self.m.actuator_trnid[i][0]
            self.d.ctrl[i] = self.d.qpos[self.m.jnt_qposadr[j]]
        self.target = [float(self.d.qpos[a]) for a in self.adr]
        self.auto: set[str] = set()
        self.weight = 0.0

    def connect(self):
        pass

    def read(self):
        return {"arm_q": [float(self.d.qpos[a]) for a in self.adr],
                "buttons": {k: (k in self.auto) for k in KEYS}, "sticks": (0.0, 0.0, 0.0)}

    def command(self, arm_q, weight, grip):
        self.target, self.weight = list(arm_q), weight

    def tick(self):
        m, d = self.m, self.d
        for _ in range(10):  # 2 ms physics, 50 Hz control; stock controller emulated by holding the base and other joints
            for a in self.act:
                d.ctrl[a] = self.target[RIGHT_ARM.index(m.actuator(a).name)]   # menagerie G1: position actuators
            self.mj.mj_step(m, d)
            d.qpos[:7] = self.base
            d.qvel[:6] = 0

    def release(self):
        self.weight = 0.0

    def close(self):
        pass


class _UnitreeArm:
    physical = True

    def __init__(self, net: str, hand: str):
        try:
            from unitree_sdk2py.core.channel import ChannelFactoryInitialize, ChannelPublisher, ChannelSubscriber
            from unitree_sdk2py.idl.default import unitree_hg_msg_dds__LowCmd_, unitree_hg_msg_dds__HandCmd_
            from unitree_sdk2py.idl.unitree_hg.msg.dds_ import LowCmd_, LowState_, HandCmd_
            from unitree_sdk2py.utils.crc import CRC
        except ImportError as e:
            raise ImportError("physical G1 needs unitree_sdk2py (docs/G1_REAL.md, .venv-g1real)") from e
        import struct
        self.struct = struct
        ChannelFactoryInitialize(0, net)
        self.cmd, self.crc, self.state = unitree_hg_msg_dds__LowCmd_(), CRC(), None
        self.pub = ChannelPublisher("rt/arm_sdk", LowCmd_)
        self.pub.Init()
        self.sub = ChannelSubscriber("rt/lowstate", LowState_)
        self.sub.Init(self._on, 10)
        self.hand = hand
        if hand == "dex3":
            self.hcmd = unitree_hg_msg_dds__HandCmd_()
            self.hpub = ChannelPublisher("rt/dex3/right/cmd", HandCmd_)
            self.hpub.Init()
        self._next = time.perf_counter()

    def _on(self, msg):
        self.state = msg

    def connect(self):
        t0 = time.time()
        while self.state is None:
            if time.time() - t0 > 10:
                raise TimeoutError("no rt/lowstate from the G1 within 10 s")
            time.sleep(DT)

    def read(self):
        s = self.state
        raw = bytes(s.wireless_remote)
        keys = self.struct.unpack("H", raw[2:4])[0]
        return {"arm_q": [s.motor_state[i].q for i in RIGHT_ARM_MOTORS],
                "buttons": {k: bool((keys >> i) & 1) for k, i in KEYS.items()},
                "sticks": (self.struct.unpack("f", raw[4:8])[0], self.struct.unpack("f", raw[20:24])[0],
                           self.struct.unpack("f", raw[8:12])[0])}

    def command(self, arm_q, weight, grip):
        self.cmd.motor_cmd[WEIGHT_SLOT].q = float(weight)
        for j, i in enumerate(RIGHT_ARM_MOTORS):
            c = self.cmd.motor_cmd[i]
            c.q, c.dq, c.kp, c.kd, c.tau = float(arm_q[j]), 0.0, KP, KD, 0.0
        if self.hand == "dex3" and grip is not None:
            for j, v in enumerate(grip):
                h = self.hcmd.motor_cmd[j]
                h.mode, h.q, h.dq, h.kp, h.kd, h.tau = 1, float(v), 0.0, 0.5, 0.1, 0.0
            self.hpub.Write(self.hcmd)

    def tick(self):
        self.cmd.crc = self.crc.Crc(self.cmd)
        self.pub.Write(self.cmd)
        self._next += DT
        delay = self._next - time.perf_counter()
        time.sleep(delay) if delay > 0 else setattr(self, "_next", time.perf_counter())

    def release(self):
        q = [self.state.motor_state[i].q for i in RIGHT_ARM_MOTORS]
        w = self.cmd.motor_cmd[WEIGHT_SLOT].q
        for k in range(25):                          # 0.5 s ramp: stock controller takes the arm back
            self.command(q, w * (1 - (k + 1) / 25), None)
            self.tick()

    def close(self):
        self.release()


class G1HandoverAdapter:
    name = "g1_handover"

    def __init__(self, backend: str = "sim", net: str = "", hand: str = "none", allow_motion: bool | str = False,
                 max_joint_speed: float = 0.5, hold_timeout_s: float = 20.0, confirm: bool | str = True, **_: Any):
        self.allow_motion = str(allow_motion).lower() in ("1", "true", "yes")
        if backend == "unitree" and not self.allow_motion:
            raise PermissionError("refusing to move a physical G1 arm without --adapter-arg allow_motion=true")
        if hand not in ("none", "dex3"):
            raise ValueError("hand must be none or dex3")
        self.vmax = min(1.0, float(max_joint_speed))
        self.hold_timeout = float(hold_timeout_s)
        self.confirm = str(confirm).lower() in ("1", "true", "yes")
        self.hand, self.backend = hand, backend
        self.arm = _SimArm() if backend == "sim" else _UnitreeArm(net, hand)
        self.plan = plan(HandoverSpec())
        self._kwargs = {"backend": backend, "net": net, "hand": hand, "allow_motion": self.allow_motion,
                        "max_joint_speed": self.vmax, "hold_timeout_s": self.hold_timeout, "confirm": self.confirm}
        self.started = False

    def info(self) -> dict[str, Any]:
        return {"sim": "physical robot" if self.arm.physical else "mujoco (G1 with hands, base held)",
                "physical": self.arm.physical, "robot": "unitree_g1 (physical)" if self.arm.physical else "unitree_g1 29-dof + hands (MuJoCo)",
                "fixed_dt": DT, "controller": "scripted_handover_ik", "controller_checksum": str(sorted(self.plan["waypoints"].items()))[:64],
                "controller_note": "IK waypoints played back at capped joint speed; arm only via rt/arm_sdk; operator-scored",
                "safety": {"max_joint_speed_rad_s": self.vmax, "kp": KP, "kd": KD, "hand": self.hand},
                "waypoints": self.plan["waypoints"], "adapter_kwargs": dict(self._kwargs)}

    # -- helpers
    def _buttons(self):
        return self.arm.read()["buttons"]

    def _wait(self, key, msg, timeout=None):
        if not self.arm.physical:
            self.arm.auto = {key}
        else:
            print(f"[handover] {msg}: press {key} (B abort, SELECT release arm).", flush=True)
        t0 = time.perf_counter()
        while True:
            b = self._buttons()
            if b.get("select"):
                raise _Stop("SELECT")
            if b.get("B") and key != "B":
                raise _Abort("B")
            if b.get(key):
                break
            if timeout and time.perf_counter() - t0 > timeout:
                raise _Abort("timeout")
            self.arm.command(self.q_cmd, self.weight, self.grip)
            self.arm.tick()
            self.t += DT
        self.arm.auto = set()

    def _move_to(self, target, name, abortable=True):
        import math
        start = list(self.q_cmd)
        dist = max(abs(a - b) for a, b in zip(target, start))
        n = max(1, int(math.ceil(dist / self.vmax / DT)))
        for k in range(1, n + 1):
            b = self._buttons()
            if b.get("select"):
                raise _Stop("SELECT")
            if b.get("B") and abortable:
                raise _Abort("B")
            a = k / n
            s = a * a * (3 - 2 * a)            # smoothstep: zero speed at both ends
            self.q_cmd = [x + (y - x) * s for x, y in zip(start, target)]
            self.arm.command(self.q_cmd, self.weight, self.grip)
            self.arm.tick()
            self.t += DT
        err = max(abs(q - t) for q, t in zip(self.arm.read()["arm_q"], target))
        self.events.append({"t": round(self.t, 3), "type": f"at_{name}", "track_err_rad": round(err, 4)})
        return err

    # -- SimAdapter
    def reset(self, task: TaskConfig, seed: int) -> None:
        if not self.started:
            self.arm.connect()
            if self.arm.physical and self.confirm:
                print("[handover] Robot STANDING under Unitree's stock controller, drink on the marked spot, person 1 m away.")
                if input("[handover] Type GO to enable arm control: ").strip() != "GO":
                    raise PermissionError("operator did not confirm")
            self.started = True
        if not self.arm.physical:
            self.arm = _SimArm()               # every sim trial starts from the same standing pose
        self.task, self.t, self.events = task, 0.0, [{"t": 0.0, "type": "task_start", "hand": self.hand}]
        self.q_home = list(self.arm.read()["arm_q"])
        self.q_cmd, self.weight, self.grip = list(self.q_home), 0.0, (DEX3_OPEN if self.hand == "dex3" else None)
        self.success, self.reason, self._done, self.track = False, None, False, {}

    def step(self) -> StepInfo:
        wp = self.plan["waypoints"]
        try:
            self._wait("A", "Drink on the mark, area clear: start")
            for k in range(25):                          # 0.5 s: hand the arm to arm_sdk
                self.weight = (k + 1) / 25
                self.arm.command(self.q_cmd, self.weight, self.grip)
                self.arm.tick()
                self.t += DT
            for name in ("pre_grasp", "grasp"):
                self.track[name] = self._move_to(wp[name], name)
            if self.hand == "dex3":
                self.grip = DEX3_CLOSE
                for _ in range(40):
                    self.arm.command(self.q_cmd, self.weight, self.grip)
                    self.arm.tick()
                    self.t += DT
            for name in ("lift", "handover"):
                self.track[name] = self._move_to(wp[name], name)
            self._wait("A", "Holding the drink out. When the person is holding it", timeout=self.hold_timeout)
            if self.hand == "dex3":
                self.grip = DEX3_OPEN
            self.events.append({"t": round(self.t, 3), "type": "released"})
            self.track["retract"] = self._move_to(wp["retract"], "retract")
            self._move_to(self.q_home, "home")
            self.arm.release()
            self.weight = 0.0
            if self.arm.physical:
                print("[handover] Score this trial: X = handed over, Y = failed.", flush=True)
                while True:
                    b = self._buttons()
                    if b.get("X") or b.get("Y"):
                        self.success = bool(b.get("X"))
                        break
                    time.sleep(DT)
            else:
                self.success = max(self.track.values()) < 0.05   # sim: every waypoint tracked within 0.05 rad
            self.reason = None if self.success else "task_failed"
        except _Abort as e:
            self._safe_exit(f"operator_abort ({e})" if str(e) != "timeout" else "hold_timeout", retract=True)
        except _Stop:
            self.arm.release()
            self._finish_fail("operator_stop")
        self._done = True
        self.events.append({"t": round(self.t, 3), "type": "task_success" if self.success else (self.reason or "task_failed")})
        return StepInfo(sim_time_s=self.t, events=[])

    def _safe_exit(self, why, retract):
        try:
            if retract:
                # B may still be held: the safe retract ignores B; only SELECT interrupts it
                self._move_to(self.plan["waypoints"]["retract"], "retract_abort", abortable=False)
                self._move_to(self.q_home, "home_abort", abortable=False)
        except (_Abort, _Stop):
            pass
        self.arm.release()
        self._finish_fail(why)

    def _finish_fail(self, why):
        self.success, self.reason = False, "timeout" if why == "hold_timeout" else "task_failed"
        self.events.append({"t": round(self.t, 3), "type": why})

    def done(self) -> bool:
        return self._done

    def result(self) -> TrialRaw:
        q = self.arm.read()["arm_q"]
        return TrialRaw(success=self.success, failure_reason=self.reason, sim_time_s=round(self.t, 3), events=self.events,
                        pose_trace=[], final_state={"robot": [round(v, 3) for v in q], "objects": {}},
                        timing={"max_track_err_rad": round(max(self.track.values() or [0.0]), 4)})

    def close(self) -> None:
        self.arm.close()


class _Abort(Exception):
    pass


class _Stop(Exception):
    pass
