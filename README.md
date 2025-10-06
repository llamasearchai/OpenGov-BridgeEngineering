# OpenGov-BridgeEngineering

<div align="center">
  <img src="docs/logo.svg" alt="OpenGov-BridgeEngineering Logo" width="200"/>
  
  <p><strong>Terminal-first toolkit for bridge planning and engineering screening</strong></p>
  
  [![Tests](https://img.shields.io/badge/tests-passing-brightgreen)](https://github.com/llamasearchai/OpenGov-BridgeEngineering)
  [![Coverage](https://img.shields.io/badge/coverage-92%25-brightgreen)](https://github.com/llamasearchai/OpenGov-BridgeEngineering)
  [![Python](https://img.shields.io/badge/python-3.11+-blue)](https://www.python.org)
  [![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
</div>

---

A professional toolkit tailored for California (CA), Indiana (IN), and Ohio (OH) bridge engineering workflows. Provides immediately usable calculators for foundations, walls, superstructure HL-93 screening, scour, costs, and permitting.

## Safety and Compliance

**WARNING: SCREENING TOOLS ONLY**

This toolkit provides preliminary screening calculations. Final design must follow AASHTO LRFD, HEC-18/20, and agency standards, using detailed analyses and peer review.

## Installation

### Using uv (recommended)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
uv venv -p 3.11
uv sync
```

### Using pip

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## CLI usage

- States:

    ```bash
    uv run opengov-bridge list-states
    ```

- Shallow foundations:

    ```bash
    uv run opengov-bridge bearing --c 25 --phi 30 --gamma 18 --B 2.0 --Df 1.5 --FS 3
    uv run opengov-bridge settlement --q 150 --B 2.0 --Es 20000 --nu 0.3 --I 1.0
    uv run opengov-bridge footing-check --load 3000 --B 2.0 --L 3.0 --c 20 --phi 28 --gamma 18 --Df 1.5
    ```

- Deep foundations:

    ```bash
    uv run opengov-bridge pile-clay --cu 60 --alpha 0.7 --perim 1.0 --L 10 --Nc 9 --Ab 0.2 --phiR 0.5
    uv run opengov-bridge pile-sand --sigma 150 --beta 0.25 --perim 1.0 --L 10 --Nq 20 --Ab 0.2 --phiR 0.5
    uv run opengov-bridge pile-group-eff --n 9 --sD 3
    ```

- Retaining walls:

    ```bash
    uv run opengov-bridge wall-stability --H 6 --B 3 --gamma 23 --p 12 --mu 0.5 --e 0.3
    ```

- Superstructure HL-93 and LRFD Strength I:

    ```bash
    uv run opengov-bridge hl93-girder --L 30 --lanes 2 --spacing 3.0
    uv run opengov-bridge lrfd-strengthI --DC 800 --DW 100 --LLM 1500 --IM 0.33
    ```

- Pier scour (HEC-18 CSU screening):

    ```bash
    uv run opengov-bridge pier-scour --y1 3.0 --a 1.0 --V 2.0 --K1 1 --K2 1 --K3 1
    ```

- Costs and permits:

    ```bash
    uv run opengov-bridge cost --area 1200 --unit 2500 --piles 60 --pilecost 9000 --abut 250000 --cont 0.25
    uv run opengov-bridge permits --envdoc true --usace true --esa true --dot true --rr false --cultural true
    ```

- Templates:

    ```bash
    uv run opengov-bridge templates --folder templates
    ```

## Notes for CA/IN/OH
- California: Caltrans manuals/amendments and CEQA coordination; scour and seismic often govern.
- Indiana/Ohio: INDOT/ODOT procedures; winter hydraulics and scour; environmental permitting with USACE and state agencies.

## Testing

Run the test suite:

```bash
pytest -v
```

Run with coverage:

```bash
pytest --cov=open_gov_bridge --cov-report=term-missing
```

Current test coverage: **92%** (25 test cases)

## License

MIT License - see [LICENSE](LICENSE) for details.

**DISCLAIMER**: This software provides screening-level calculations only. All results must be verified by licensed professional engineers.

---

<div align="center">
  <p>Built for professional bridge engineers working on CA/IN/OH projects</p>
</div>
