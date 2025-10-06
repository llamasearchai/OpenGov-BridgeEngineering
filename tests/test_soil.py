from __future__ import annotations

import pytest
from open_gov_bridge.soil import BearingInputs, terzaghi_bearing, SettlementInputs, elastic_settlement

def test_bearing_and_settlement() -> None:
    b = terzaghi_bearing(BearingInputs(c_kPa=25.0, phi_deg=30.0, gamma_kN_m3=18.0, B_m=2.0, Df_m=1.5, FS=3.0))
    assert b.q_allow_kPa > 0.0
    s = elastic_settlement(SettlementInputs(q_kPa=150.0, B_m=2.0, Es_kPa=20000.0))
    assert s >= 0.0

def test_bearing_purely_cohesive_soil() -> None:
    b = terzaghi_bearing(BearingInputs(c_kPa=50.0, phi_deg=0.0, gamma_kN_m3=18.0, B_m=2.0, Df_m=1.5, FS=3.0))
    assert b.q_allow_kPa > 0.0
    assert b.q_ult_kPa > b.q_allow_kPa

def test_settlement_with_custom_parameters() -> None:
    s = elastic_settlement(SettlementInputs(q_kPa=200.0, B_m=3.0, Es_kPa=15000.0, nu=0.35, influence=0.9))
    assert s > 0.0

def test_settlement_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        elastic_settlement(SettlementInputs(q_kPa=150.0, B_m=0.0, Es_kPa=20000.0))
    with pytest.raises(ValueError):
        elastic_settlement(SettlementInputs(q_kPa=150.0, B_m=2.0, Es_kPa=0.0))
