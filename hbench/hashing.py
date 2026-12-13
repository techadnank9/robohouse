from __future__ import annotations

import hashlib
import json
from typing import Any


def _round(obj: Any, decimals: int) -> Any:
    if isinstance(obj, float):
        r = round(obj, decimals)
        return 0.0 if r == 0 else r  # normalise -0.0
    if isinstance(obj, dict):
        return {str(k): _round(v, decimals) for k, v in sorted(obj.items())}
    if isinstance(obj, (list, tuple)):
        return [_round(v, decimals) for v in obj]
    return obj


def state_hash(final_state: dict, decimals: int = 4) -> str:
    """sha256 of the final robot + object state, rounded. What `verify` compares."""
    canon = json.dumps(_round(final_state, decimals), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canon.encode()).hexdigest()[:16]


def file_sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()
