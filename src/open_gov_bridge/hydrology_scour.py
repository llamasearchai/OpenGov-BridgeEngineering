from __future__ import annotations

from dataclasses import dataclass
import math

@dataclass(frozen=True)
class PierScourInputs:
    depth_y1_m: float
    pier_width_m: float
    velocity_mps: float
    K1: float = 1.0
    K2: float = 1.0
    K3: float = 1.0
    g: float = 9.80665

def csu_pier_scour_depth(inp: PierScourInputs) -> float:
    """
    HEC-18 CSU equation (screening):
    ys/y1 = 2.0*K1*K2*K3*(a/y1)^0.65 * Fr^0.43
    """
    y1 = inp.depth_y1_m
    a = inp.pier_width_m
    if y1 <= 0 or a <= 0 or inp.velocity_mps <= 0:
        raise ValueError("depth, pier width, velocity must be > 0")
    Fr = inp.velocity_mps / math.sqrt(inp.g * y1)
    ratio = 2.0 * inp.K1 * inp.K2 * inp.K3 * (a / y1) ** 0.65 * (Fr ** 0.43)
    ys = ratio * y1
    return float(ys)
