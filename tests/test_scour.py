from __future__ import annotations

import pytest
from open_gov_bridge.hydrology_scour import PierScourInputs, csu_pier_scour_depth

def test_csu_pier_scour() -> None:
    ys = csu_pier_scour_depth(PierScourInputs(depth_y1_m=3.0, pier_width_m=1.0, velocity_mps=2.0))
    assert ys > 0.0

def test_csu_pier_scour_with_custom_k_factors() -> None:
    ys = csu_pier_scour_depth(PierScourInputs(
        depth_y1_m=4.0, 
        pier_width_m=1.5, 
        velocity_mps=2.5,
        K1=1.1,
        K2=1.0,
        K3=1.1
    ))
    assert ys > 0.0

def test_csu_pier_scour_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        csu_pier_scour_depth(PierScourInputs(depth_y1_m=0.0, pier_width_m=1.0, velocity_mps=2.0))
    with pytest.raises(ValueError):
        csu_pier_scour_depth(PierScourInputs(depth_y1_m=3.0, pier_width_m=0.0, velocity_mps=2.0))
    with pytest.raises(ValueError):
        csu_pier_scour_depth(PierScourInputs(depth_y1_m=3.0, pier_width_m=1.0, velocity_mps=0.0))
