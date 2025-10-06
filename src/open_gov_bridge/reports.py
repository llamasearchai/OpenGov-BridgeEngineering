from __future__ import annotations

from pathlib import Path
import pandas as pd

def write_templates(folder: Path) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(columns=["load_kN","B_m","L_m","c_kPa","phi_deg","gamma_kN_m3","Df_m","FS"]).to_csv(folder / "footing_bearing_template.csv", index=False)
    pd.DataFrame(columns=["depth_y1_m","pier_width_m","velocity_mps","K1","K2","K3"]).to_csv(folder / "pier_scour_template.csv", index=False)
    pd.DataFrame(columns=["deck_area_m2","deck_unit_cost_usd_m2","num_piles","pile_cost_usd","abutment_cost_usd","contingency"]).to_csv(folder / "cost_template.csv", index=False)
