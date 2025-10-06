from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Literal

StateCode = Literal["CA", "IN", "OH"]

@dataclass(frozen=True)
class StateProfile:
    code: StateCode
    name: str
    agencies: List[str]
    notes: str

def _ca() -> StateProfile:
    return StateProfile(
        code="CA",
        name="California",
        agencies=["Caltrans", "CPUC (rail crossings)", "RWQCB/USACE (permits)"],
        notes="AASHTO LRFD with Caltrans amendments; CEQA and environmental permitting coordination.",
    )

def _in_() -> StateProfile:
    return StateProfile(
        code="IN",
        name="Indiana",
        agencies=["INDOT", "USACE/IDEM (waterways)"],
        notes="AASHTO LRFD with INDOT procedures; winter conditions and scour are key.",
    )

def _oh() -> StateProfile:
    return StateProfile(
        code="OH",
        name="Ohio",
        agencies=["ODOT", "USACE/OEPA (waterways)"],
        notes="AASHTO LRFD with ODOT BDM; Great Lakes/river hydraulics and scour.",
    )

_REGISTRY: Dict[StateCode, StateProfile] = {"CA": _ca(), "IN": _in_(), "OH": _oh()}

def list_states() -> list[StateProfile]:
    return [p for _, p in sorted(_REGISTRY.items(), key=lambda kv: kv[0])]

def get_state(code: StateCode) -> StateProfile:
    if code not in _REGISTRY:
        raise KeyError(f"Unsupported state '{code}'. Supported: {', '.join(_REGISTRY.keys())}")
    return _REGISTRY[code]
