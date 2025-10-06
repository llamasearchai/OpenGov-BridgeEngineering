from __future__ import annotations

from open_gov_bridge.deep_piles import PileClayInputs, pile_axial_clay_capacity_kN, PileSandInputs, pile_axial_sand_capacity_kN, group_efficiency_broms

def test_pile_capacities() -> None:
    Qc = pile_axial_clay_capacity_kN(PileClayInputs(cu_kPa=60.0, alpha=0.7, perimeter_m=1.0, length_m=10.0, Nc=9.0, Ab_m2=0.2, phiR=0.5))
    assert Qc > 0.0
    Qs = pile_axial_sand_capacity_kN(PileSandInputs(sigma_v_eff_kPa=150.0, beta=0.25, perimeter_m=1.0, length_m=10.0, Nq=20.0, Ab_m2=0.2, phiR=0.5))
    assert Qs > 0.0
    e = group_efficiency_broms(9, 3.0)
    assert 0.5 <= e <= 1.0

def test_pile_group_efficiency_single_pile() -> None:
    e = group_efficiency_broms(1, 3.0)
    assert e == 1.0

def test_pile_group_efficiency_wide_spacing() -> None:
    e = group_efficiency_broms(9, 6.0)
    assert e == 1.0

def test_pile_group_efficiency_close_spacing() -> None:
    e = group_efficiency_broms(16, 2.5)
    assert 0.5 <= e < 1.0
