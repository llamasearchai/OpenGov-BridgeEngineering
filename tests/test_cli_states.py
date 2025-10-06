from __future__ import annotations

import pytest
from typer.testing import CliRunner
from open_gov_bridge.cli import app
from open_gov_bridge.states import get_state, list_states

runner = CliRunner()

def test_list_states() -> None:
    r = runner.invoke(app, ["list-states"])
    assert r.exit_code == 0
    assert "California" in r.stdout and "Indiana" in r.stdout and "Ohio" in r.stdout

def test_get_state_ca() -> None:
    state = get_state("CA")
    assert state.code == "CA"
    assert state.name == "California"
    assert "Caltrans" in state.agencies

def test_get_state_in() -> None:
    state = get_state("IN")
    assert state.code == "IN"
    assert state.name == "Indiana"

def test_get_state_oh() -> None:
    state = get_state("OH")
    assert state.code == "OH"
    assert state.name == "Ohio"

def test_get_state_invalid() -> None:
    with pytest.raises(KeyError):
        get_state("TX")

def test_list_states_function() -> None:
    states = list_states()
    assert len(states) == 3
    assert states[0].code == "CA"
