from __future__ import annotations

import math

g = 9.80665  # m/s^2
gamma_w_kN_m3 = 9.81  # unit weight of water (kN/m^3)

def kN_per_m2_to_kPa(x: float) -> float:
    return float(x)

def psi_to_kPa(x: float) -> float:
    return float(x * 6.89476)
