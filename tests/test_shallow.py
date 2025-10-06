from __future__ import annotations

from open_gov_bridge.shallow import FootingDesignInputs, footing_bearing_check

def test_footing_bearing_check() -> None:
    res = footing_bearing_check(FootingDesignInputs(load_kN=3000.0, B_guess_m=2.0, L_guess_m=3.0, c_kPa=20.0, phi_deg=28.0, gamma_kN_m3=18.0, Df_m=1.5, FS=3.0))
    assert res.q_apply_kPa > 0 and res.q_allow_kPa > 0
