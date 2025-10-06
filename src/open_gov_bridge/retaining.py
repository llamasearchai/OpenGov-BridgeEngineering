from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class GravityWallInputs:
    height_m: float
    base_width_m: float
    unit_weight_kN_m3: float
    backfill_kPa: float
    friction_coeff: float = 0.5
    toe_to_resultant_m: float = 0.0  # resultant eccentricity rel. base center (+toe)

@dataclass(frozen=True)
class WallStabilityResult:
    FS_slide: float
    FS_overturn: float
    toe_pressure_kPa: float
    heel_pressure_kPa: float
    OK: bool

def wall_external_stability(inp: GravityWallInputs) -> WallStabilityResult:
    W = inp.unit_weight_kN_m3 * inp.height_m * inp.base_width_m  # kN per meter out-of-plane (unit thickness)
    H = inp.backfill_kPa * inp.height_m  # resultant horizontal (screening)
    FSs = (inp.friction_coeff * W) / max(1e-6, H)
    Mr = W * (inp.base_width_m / 2.0 - inp.toe_to_resultant_m)
    Mo = H * inp.height_m / 3.0
    FSo = Mr / max(1e-6, Mo)
    # Linear base pressure distribution
    e = inp.toe_to_resultant_m
    R = W
    q_avg = R / inp.base_width_m
    q_max = q_avg * (1 + 6 * e / inp.base_width_m)
    q_min = q_avg * (1 - 6 * e / inp.base_width_m)
    return WallStabilityResult(FS_slide=float(FSs), FS_overturn=float(FSo), toe_pressure_kPa=float(q_max), heel_pressure_kPa=float(q_min), OK=(FSs >= 1.5 and FSo >= 2.0 and q_min >= 0.0))
