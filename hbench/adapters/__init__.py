from __future__ import annotations


def get_adapter(name: str, **kwargs):
    if name == "mock":
        from .mock import MockAdapter
        return MockAdapter(**kwargs)
    if name == "unity":
        from .unity import UnityAdapter
        return UnityAdapter(**kwargs)
    raise ValueError(f"unknown adapter: {name}")
