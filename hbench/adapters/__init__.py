from __future__ import annotations


def get_adapter(name: str, **kwargs):
    if name == "mock":
        from .mock import MockAdapter
        return MockAdapter(**kwargs)
    if name == "unity":
        from .unity import UnityAdapter
        return UnityAdapter(**kwargs)
    if name == "process":
        from .process import ProcessAdapter
        return ProcessAdapter(**kwargs)
    if name == "mujoco_g1":
        from .mujoco_g1 import MujocoG1Adapter
        return MujocoG1Adapter(**kwargs)
    if name == "g1_walk":
        from .g1_walk import G1WalkAdapter
        return G1WalkAdapter(**kwargs)
    if name == "kinema": from .kinema import KinemaAdapter; return KinemaAdapter(**kwargs)
    if name == "g1_real":
        from .g1_real import G1RealAdapter
        return G1RealAdapter(**kwargs)
    if name == "g1_handover":
        from .g1_handover import G1HandoverAdapter
        return G1HandoverAdapter(**kwargs)
    raise ValueError(f"unknown adapter: {name}")
