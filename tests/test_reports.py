from __future__ import annotations

from pathlib import Path
import tempfile
import os
from open_gov_bridge.reports import write_templates

def test_write_templates() -> None:
    with tempfile.TemporaryDirectory() as tmpdir:
        folder = Path(tmpdir) / "test_templates"
        write_templates(folder)
        
        assert (folder / "footing_bearing_template.csv").exists()
        assert (folder / "pier_scour_template.csv").exists()
        assert (folder / "cost_template.csv").exists()
        
        # Verify footing template has correct columns
        with open(folder / "footing_bearing_template.csv", "r") as f:
            header = f.readline().strip()
            assert "load_kN" in header
            assert "B_m" in header
            assert "phi_deg" in header
