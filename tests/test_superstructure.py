from __future__ import annotations

from open_gov_bridge.superstructure import HL93Inputs, hl93_simple_span_girder, StrengthIInputs, lrfd_strength_I_demand

def test_hl93_and_strengthI() -> None:
    d = hl93_simple_span_girder(HL93Inputs(span_m=30.0, lanes=2, girder_spacing_m=3.0))
    assert d.M_kNm > 0 and d.V_kN > 0
    Mu = lrfd_strength_I_demand(StrengthIInputs(DC_kN_m=800.0, DW_kN_m=100.0, LL_M_kNm=1500.0))
    assert Mu > 0
