from __future__ import annotations

from open_gov_bridge.cost import CostInputs, bridge_cost
from open_gov_bridge.permits import PermitsInputs, permits_check

def test_cost_and_permits() -> None:
    cr = bridge_cost(CostInputs(deck_area_m2=1000.0, deck_unit_cost_usd_m2=2500.0, num_piles=50, pile_cost_usd=8000.0, abutment_cost_usd=200000.0, contingency=0.25))
    assert cr.total_usd > 0.0
    pr = permits_check(PermitsInputs(nepa_or_ceqa=True, usace_404_401=False, esa_consult=True, dot_encroachment=True, railroad_coord=False, cultural_resources=True))
    assert pr.ready is False
    assert "usace_404_401" in pr.missing
