from __future__ import annotations

from dataclasses import dataclass
import math

@dataclass(frozen=True)
class BearingInputs:
    c_kPa: float        # cohesion
    phi_deg: float      # friction angle
    gamma_kN_m3: float  # soil unit weight
    B_m: float          # footing width
    Df_m: float         # embedment depth
    FS: float = 3.0

@dataclass(frozen=True)
class BearingResult:
    q_ult_kPa: float
    q_allow_kPa: float

def terzaghi_bearing(b: BearingInputs) -> BearingResult:
    phi = math.radians(max(0.0, b.phi_deg))
    Nq = math.e ** (math.pi * math.tan(phi)) * (math.tan(math.radians(45) + phi / 2.0) ** 2)
    Nc = (Nq - 1.0) / math.tan(phi) if phi > 1e-6 else 5.14
    Ngamma = 2.0 * (Nq + 1.0) * math.tan(phi)
    q_ult = b.c_kPa * Nc + b.gamma_kN_m3 * b.Df_m * Nq + 0.5 * b.gamma_kN_m3 * b.B_m * Ngamma
    q_allow = q_ult / max(1.1, b.FS)
    return BearingResult(q_ult_kPa=float(q_ult), q_allow_kPa=float(q_allow))

@dataclass(frozen=True)
class SettlementInputs:
    q_kPa: float
    B_m: float
    Es_kPa: float
    nu: float = 0.3
    influence: float = 1.0

def elastic_settlement(s: SettlementInputs) -> float:
    """
    s ≈ I * (q * B / Es) * (1 - nu^2) (m). Screening only.
    """
    if s.Es_kPa <= 0 or s.B_m <= 0:
        raise ValueError("Es and B must be > 0")
    return float(s.influence * (s.q_kPa * s.B_m / s.Es_kPa) * (1.0 - s.nu ** 2))
