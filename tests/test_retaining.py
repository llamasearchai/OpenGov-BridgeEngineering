from __future__ import annotations

from open_gov_bridge.retaining import GravityWallInputs, wall_external_stability

def test_wall_external_stability() -> None:
    res = wall_external_stability(GravityWallInputs(height_m=6.0, base_width_m=3.0, unit_weight_kN_m3=23.0, backfill_kPa=12.0, friction_coeff=0.5, toe_to_resultant_m=0.3))
    assert res.FS_slide > 0 and res.FS_overturn > 0
