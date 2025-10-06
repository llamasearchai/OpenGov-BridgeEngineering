from __future__ import annotations

from dataclasses import dataclass
import math

@dataclass(frozen=True)
class PileClayInputs:
    cu_kPa: float
    alpha: float
    perimeter_m: float
    length_m: float
    Nc: float = 9.0
    Ab_m2: float = 0.0
    phiR: float = 0.5  # resistance factor screening

def pile_axial_clay_capacity_kN(inp: PileClayInputs) -> float:
    Qs = inp.alpha * inp.cu_kPa * inp.perimeter_m * inp.length_m
    Qb = inp.Nc * inp.cu_kPa * inp.Ab_m2
    return float(inp.phiR * (Qs + Qb) / 1.0)

@dataclass(frozen=True)
class PileSandInputs:
    sigma_v_eff_kPa: float
    beta: float
    perimeter_m: float
    length_m: float
    Nq: float
    Ab_m2: float
    phiR: float = 0.5

def pile_axial_sand_capacity_kN(inp: PileSandInputs) -> float:
    Qs = inp.beta * inp.sigma_v_eff_kPa * inp.perimeter_m * inp.length_m
    Qb = inp.Nq * inp.sigma_v_eff_kPa * inp.Ab_m2
    return float(inp.phiR * (Qs + Qb))

def group_efficiency_broms(n: int, spacing_d: float) -> float:
    """
    Screening group efficiency: reduce for close spacing (center-to-center / diameter).
    """
    if n <= 1:
        return 1.0
    if spacing_d >= 6.0:
        return 1.0
    return max(0.5, 0.2 + 0.13 * spacing_d)
