from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.theme import Theme

from .states import list_states
from .soil import BearingInputs, terzaghi_bearing, SettlementInputs, elastic_settlement
from .shallow import FootingDesignInputs, footing_bearing_check
from .deep_piles import PileClayInputs, pile_axial_clay_capacity_kN, PileSandInputs, pile_axial_sand_capacity_kN, group_efficiency_broms
from .retaining import GravityWallInputs, wall_external_stability
from .superstructure import HL93Inputs, hl93_simple_span_girder, StrengthIInputs, lrfd_strength_I_demand
from .hydrology_scour import PierScourInputs, csu_pier_scour_depth
from .cost import CostInputs, bridge_cost
from .permits import PermitsInputs, permits_check
from .reports import write_templates

app = typer.Typer(help="OpenGov-BridgeEngineering: Bridge planning and engineering screening (CA/IN/OH).")
console = Console(theme=Theme({"info": "cyan", "error": "red", "success": "green"}))


@app.command("list-states")
def cmd_list_states() -> None:
    lines = [f"{p.code}: {p.name} — Agencies: {', '.join(p.agencies)}. {p.notes}" for p in list_states()]
    console.print(Panel("\n".join(lines), title="Supported States"))


@app.command("bearing")
def cmd_bearing(
    c_kPa: float = typer.Option(..., "--c"),
    phi_deg: float = typer.Option(..., "--phi"),
    gamma: float = typer.Option(..., "--gamma"),
    B: float = typer.Option(..., "--B"),
    Df: float = typer.Option(..., "--Df"),
    FS: float = typer.Option(3.0, "--FS"),
) -> None:
    res = terzaghi_bearing(BearingInputs(c_kPa=c_kPa, phi_deg=phi_deg, gamma_kN_m3=gamma, B_m=B, Df_m=Df, FS=FS))
    console.print(Panel(f"q_ult ≈ {res.q_ult_kPa:.0f} kPa\nq_allow ≈ {res.q_allow_kPa:.0f} kPa", title="Terzaghi Bearing"))


@app.command("settlement")
def cmd_settlement(
    q_kPa: float = typer.Option(..., "--q"),
    B: float = typer.Option(..., "--B"),
    Es_kPa: float = typer.Option(..., "--Es"),
    nu: float = typer.Option(0.3, "--nu"),
    I: float = typer.Option(1.0, "--I"),
) -> None:
    s = elastic_settlement(SettlementInputs(q_kPa=q_kPa, B_m=B, Es_kPa=Es_kPa, nu=nu, influence=I))
    console.print(Panel(f"s ≈ {s*1000:.1f} mm", title="Elastic Settlement"))


@app.command("footing-check")
def cmd_footing_check(
    load_kN: float = typer.Option(..., "--load"),
    B: float = typer.Option(..., "--B"),
    L: float = typer.Option(..., "--L"),
    c: float = typer.Option(..., "--c"),
    phi: float = typer.Option(..., "--phi"),
    gamma: float = typer.Option(..., "--gamma"),
    Df: float = typer.Option(..., "--Df"),
    FS: float = typer.Option(3.0, "--FS"),
) -> None:
    res = footing_bearing_check(FootingDesignInputs(load_kN=load_kN, B_guess_m=B, L_guess_m=L, c_kPa=c, phi_deg=phi, gamma_kN_m3=gamma, Df_m=Df, FS=FS))
    console.print(Panel(f"q_apply ≈ {res.q_apply_kPa:.0f} kPa\nq_allow ≈ {res.q_allow_kPa:.0f} kPa\nBearing OK: {res.OK}", title="Footing Bearing Check"))


@app.command("pile-clay")
def cmd_pile_clay(
    cu: float = typer.Option(..., "--cu"),
    alpha: float = typer.Option(..., "--alpha"),
    perim: float = typer.Option(..., "--perim"),
    L: float = typer.Option(..., "--L"),
    Nc: float = typer.Option(9.0, "--Nc"),
    Ab: float = typer.Option(0.0, "--Ab"),
    phiR: float = typer.Option(0.5, "--phiR"),
) -> None:
    Q = pile_axial_clay_capacity_kN(PileClayInputs(cu_kPa=cu, alpha=alpha, perimeter_m=perim, length_m=L, Nc=Nc, Ab_m2=Ab, phiR=phiR))
    console.print(Panel(f"Pile axial capacity ≈ {Q:.0f} kN (screening)", title="Pile in Clay"))


@app.command("pile-sand")
def cmd_pile_sand(
    sigma_eff: float = typer.Option(..., "--sigma"),
    beta: float = typer.Option(..., "--beta"),
    perim: float = typer.Option(..., "--perim"),
    L: float = typer.Option(..., "--L"),
    Nq: float = typer.Option(..., "--Nq"),
    Ab: float = typer.Option(..., "--Ab"),
    phiR: float = typer.Option(0.5, "--phiR"),
) -> None:
    Q = pile_axial_sand_capacity_kN(PileSandInputs(sigma_v_eff_kPa=sigma_eff, beta=beta, perimeter_m=perim, length_m=L, Nq=Nq, Ab_m2=Ab, phiR=phiR))
    console.print(Panel(f"Pile axial capacity ≈ {Q:.0f} kN (screening)", title="Pile in Sand"))


@app.command("pile-group-eff")
def cmd_pile_group_eff(
    n: int = typer.Option(..., "--n"),
    spacing_d: float = typer.Option(..., "--sD"),
) -> None:
    e = group_efficiency_broms(n, spacing_d)
    console.print(Panel(f"Group efficiency ≈ {e:.2f}", title="Pile Group Efficiency"))


@app.command("wall-stability")
def cmd_wall_stability(
    H: float = typer.Option(..., "--H"),
    B: float = typer.Option(..., "--B"),
    gamma: float = typer.Option(..., "--gamma"),
    backfill_kPa: float = typer.Option(..., "--p"),
    mu: float = typer.Option(0.5, "--mu"),
    e: float = typer.Option(0.0, "--e"),
) -> None:
    res = wall_external_stability(GravityWallInputs(height_m=H, base_width_m=B, unit_weight_kN_m3=gamma, backfill_kPa=backfill_kPa, friction_coeff=mu, toe_to_resultant_m=e))
    console.print(Panel(f"FS_slide={res.FS_slide:.2f}\nFS_OT={res.FS_overturn:.2f}\nq_toe={res.toe_pressure_kPa:.0f} kPa\nq_heel={res.heel_pressure_kPa:.0f} kPa\nOK: {res.OK}", title="Gravity Wall Stability"))


@app.command("hl93-girder")
def cmd_hl93_girder(
    L: float = typer.Option(..., "--L"),
    lanes: int = typer.Option(1, "--lanes"),
    spacing: float = typer.Option(..., "--spacing"),
) -> None:
    d = hl93_simple_span_girder(HL93Inputs(span_m=L, lanes=lanes, girder_spacing_m=spacing))
    console.print(Panel(f"M ≈ {d.M_kNm:.0f} kN·m\nV ≈ {d.V_kN:.0f} kN", title="HL-93 Per Girder (Screening)"))


@app.command("lrfd-strengthI")
def cmd_lrfd_strengthI(
    DC: float = typer.Option(..., "--DC"),
    DW: float = typer.Option(0.0, "--DW"),
    LL_M: float = typer.Option(..., "--LLM"),
    IM: float = typer.Option(0.33, "--IM"),
    phi: float = typer.Option(1.0, "--phi"),
) -> None:
    Mu = lrfd_strength_I_demand(StrengthIInputs(DC_kN_m=DC, DW_kN_m=DW, LL_M_kNm=LL_M, IM=IM, phi=phi))
    console.print(Panel(f"Factored Strength I M ≈ {Mu:.0f} kN·m (per girder)", title="LRFD Strength I"))


@app.command("pier-scour")
def cmd_pier_scour(
    y1: float = typer.Option(..., "--y1"),
    a: float = typer.Option(..., "--a"),
    V: float = typer.Option(..., "--V"),
    K1: float = typer.Option(1.0, "--K1"),
    K2: float = typer.Option(1.0, "--K2"),
    K3: float = typer.Option(1.0, "--K3"),
) -> None:
    ys = csu_pier_scour_depth(PierScourInputs(depth_y1_m=y1, pier_width_m=a, velocity_mps=V, K1=K1, K2=K2, K3=K3))
    console.print(Panel(f"Pier scour depth ys ≈ {ys:.2f} m (screening)", title="HEC-18 CSU Pier Scour"))


@app.command("cost")
def cmd_cost(
    area: float = typer.Option(..., "--area"),
    deck_unit: float = typer.Option(..., "--unit"),
    piles: int = typer.Option(..., "--piles"),
    pile_cost: float = typer.Option(..., "--pilecost"),
    abut: float = typer.Option(0.0, "--abut"),
    cont: float = typer.Option(0.25, "--cont"),
) -> None:
    cr = bridge_cost(CostInputs(deck_area_m2=area, deck_unit_cost_usd_m2=deck_unit, num_piles=piles, pile_cost_usd=pile_cost, abutment_cost_usd=abut, contingency=cont))
    console.print(Panel(f"Direct: ${cr.direct_usd:,.0f}\nContingency: ${cr.contingency_usd:,.0f}\nTotal: ${cr.total_usd:,.0f}", title="Bridge Cost"))


@app.command("permits")
def cmd_permits(
    ceqa_or_nepa: bool = typer.Option(True, "--envdoc"),
    usace: bool = typer.Option(True, "--usace"),
    esa: bool = typer.Option(True, "--esa"),
    dot: bool = typer.Option(True, "--dot"),
    rr: bool = typer.Option(False, "--rr"),
    cultural: bool = typer.Option(True, "--cultural"),
) -> None:
    pr = permits_check(PermitsInputs(nepa_or_ceqa=ceqa_or_nepa, usace_404_401=usace, esa_consult=esa, dot_encroachment=dot, railroad_coord=rr, cultural_resources=cultural))
    msg = "READY" if pr.ready else "MISSING: " + ", ".join(pr.missing)
    console.print(Panel(msg, title="Permits Checklist"))


@app.command("templates")
def cmd_templates(folder: Path = typer.Option(Path("templates"), "--folder")) -> None:
    write_templates(folder)
    console.print(Panel(f"Wrote templates to {folder}", title="Templates"))


if __name__ == "__main__":
    app()
