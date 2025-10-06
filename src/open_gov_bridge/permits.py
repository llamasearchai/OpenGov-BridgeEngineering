from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True)
class PermitsInputs:
    nepa_or_ceqa: bool
    usace_404_401: bool
    esa_consult: bool
    dot_encroachment: bool
    railroad_coord: bool
    cultural_resources: bool

@dataclass(frozen=True)
class PermitsResult:
    ready: bool
    missing: list[str]

def permits_check(inp: PermitsInputs) -> PermitsResult:
    checks = {
        "nepa_or_ceqa": inp.nepa_or_ceqa,
        "usace_404_401": inp.usace_404_401,
        "esa_consult": inp.esa_consult,
        "dot_encroachment": inp.dot_encroachment,
        "railroad_coord": inp.railroad_coord,
        "cultural_resources": inp.cultural_resources,
    }
    missing = [k for k, ok in checks.items() if not ok]
    return PermitsResult(ready=len(missing) == 0, missing=missing)
