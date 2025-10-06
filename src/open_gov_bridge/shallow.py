from __future__ import annotations

from dataclasses import dataclass

from .soil import terzaghi_bearing, BearingInputs

@dataclass(frozen=True)
class FootingDesignInputs:
    load_kN: float
    B_guess_m: float
    L_guess_m: float
    c_kPa: float
    phi_deg: float
    gamma_kN_m3: float
    Df_m: float
    FS: float = 3.0

@dataclass(frozen=True)
class FootingDesignResult:
    q_apply_kPa: float
    q_allow_kPa: float
    OK: bool

def footing_bearing_check(inp: FootingDesignInputs) -> FootingDesignResult:
    area = inp.B_guess_m * inp.L_guess_m
    q_apply = inp.load_kN / max(1e-6, area)
    bres = terzaghi_bearing(BearingInputs(c_kPa=inp.c_kPa, phi_deg=inp.phi_deg, gamma_kN_m3=inp.gamma_kN_m3, B_m=inp.B_guess_m, Df_m=inp.Df_m, FS=inp.FS))
    return FootingDesignResult(q_apply_kPa=float(q_apply), q_allow_kPa=bres.q_allow_kPa, OK=(q_apply <= bres.q_allow_kPa + 1e-9))
