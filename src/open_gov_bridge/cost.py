from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class CostInputs:
    deck_area_m2: float
    deck_unit_cost_usd_m2: float
    num_piles: int
    pile_cost_usd: float
    abutment_cost_usd: float = 0.0
    contingency: float = 0.25

@dataclass(frozen=True)
class CostResult:
    direct_usd: float
    contingency_usd: float
    total_usd: float

def bridge_cost(inp: CostInputs) -> CostResult:
    direct = inp.deck_area_m2 * inp.deck_unit_cost_usd_m2 + inp.num_piles * inp.pile_cost_usd + inp.abutment_cost_usd
    cont = direct * max(0.0, inp.contingency)
    return CostResult(direct_usd=float(direct), contingency_usd=float(cont), total_usd=float(direct + cont))
