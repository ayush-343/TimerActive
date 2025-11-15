from typing import Tuple
import numpy as np


def _to_numpy(point: Tuple[int, int]):
    return np.array(point, dtype=float)


def angle(a: Tuple[int, int], b: Tuple[int, int], c: Tuple[int, int]) -> float:
    """Returns the angle ABC in degrees."""
    a_vec, b_vec, c_vec = _to_numpy(a), _to_numpy(b), _to_numpy(c)
    ba, bc = a_vec - b_vec, c_vec - b_vec
    norm_ba = np.linalg.norm(ba)
    norm_bc = np.linalg.norm(bc)
    if norm_ba == 0 or norm_bc == 0:
        return 0.0
    cos_angle = np.dot(ba, bc) / (norm_ba * norm_bc)
    cos_angle = np.clip(cos_angle, -1.0, 1.0)
    return float(np.degrees(np.arccos(cos_angle)))


def midpoint(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    mid = (_to_numpy(a) + _to_numpy(b)) / 2
    return int(mid[0]), int(mid[1])
