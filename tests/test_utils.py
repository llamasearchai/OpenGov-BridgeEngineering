from __future__ import annotations

from open_gov_bridge.utils import kN_per_m2_to_kPa, psi_to_kPa, g, gamma_w_kN_m3

def test_kN_per_m2_to_kPa() -> None:
    result = kN_per_m2_to_kPa(100.0)
    assert result == 100.0

def test_psi_to_kPa() -> None:
    result = psi_to_kPa(10.0)
    assert abs(result - 68.9476) < 0.01

def test_constants() -> None:
    assert abs(g - 9.80665) < 0.0001
    assert abs(gamma_w_kN_m3 - 9.81) < 0.01
