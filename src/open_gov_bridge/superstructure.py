from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class HL93Inputs:
    span_m: float
    lanes: int
    girder_spacing_m: float
    lane_load_kN_m: float = 9.34    # ~0.64 klf ≈ 9.34 kN/m
    truck_kN: float = 320.0         # screening equivalent concentrated (kN)
    IM: float = 0.33                # impact

@dataclass(frozen=True)
class GirderDemand:
    M_kNm: float
    V_kN: float

def hl93_simple_span_girder(inp: HL93Inputs) -> GirderDemand:
    """
    Screening moments/shears per girder using tributary width and simple-span formulas.
    M ≈ wL^2/8 + α * P * L/4; V ≈ wL/2 + β * P. α≈0.9, β≈0.6 for screening.
    """
    w_lane = inp.lane_load_kN_m
    P = inp.truck_kN * (1.0 + inp.IM)
    L = inp.span_m
    # Tributary width per girder = spacing; per-lane distribution approximate: scale by lanes (min 1)
    lanes = max(1, inp.lanes)
    w_per_girder = (w_lane * lanes) * inp.girder_spacing_m / max(1.0, lanes * inp.girder_spacing_m) * lanes
    # Simplify: proportion lane load to girder by spacing
    w_per_girder = w_lane * inp.girder_spacing_m
    M = w_per_girder * (L ** 2) / 8.0 + 0.9 * P * L / 4.0
    V = w_per_girder * L / 2.0 + 0.6 * P
    return GirderDemand(M_kNm=float(M), V_kN=float(V))

@dataclass(frozen=True)
class StrengthIInputs:
    DC_kN_m: float   # self-weight line load per girder
    DW_kN_m: float   # future wearing/secondaries
    LL_M_kNm: float  # live load moment per girder
    IM: float = 0.33
    phi: float = 1.0

def lrfd_strength_I_demand(inp: StrengthIInputs) -> float:
    """
    Return factored moment demand (kN-m). Screening Strength I combo.
    """
    LLf = (1.0 + inp.IM) * inp.LL_M_kNm
    return float(1.25 * inp.DC_kN_m + 1.5 * inp.DW_kN_m + 1.75 * LLf)
