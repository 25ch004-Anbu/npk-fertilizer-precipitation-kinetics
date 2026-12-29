# `J-04` — Acid-Extracted Waste-Derived Liquid Fertilizer Precipitation & Storage Stability Kinetics Model

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Waste Recovery & Circular Economy | **Tier:** Intermediate | **Priority Score:** 8.44/10 (Rank #18)  
> **Contribution Class:** `Method Upgrade for I-04 (Wokwi -> Physics)` | **Data Provenance:** `deterministic_aqueous_kinetics`

## Engineering Problem
Directly complements `I-04` (`E:/KANI-NPK`): acid-extracted liquid NPK fertilizers derived from bone/ash/organic waste experience pH drift, supersaturation, and slow precipitation of Ca/Mg phosphates during 30-day storage, causing nutrient loss and clogging!

## Scope & Implementation Summary
Supersaturation-driven calcium/magnesium-phosphate precipitation, crystal-growth kinetics, and 28-day storage turbidity/clogging index simulator supporting I-04 NPK liquid fertilizer IoT rig.

## Mathematical Model & Governing Equations
- Supersaturation ratio: $S = \left(\frac{IAP}{K_{sp}}\right)^{1/2}$
- Precipitation kinetics: $\frac{dC}{dt} = -k_p (C - C_{eq})^2$ (2nd-order growth above $K_{sp}$)
- Arrhenius temperature coupling for Indian storage (20 °C vs 40 °C)

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/npk-fertilizer-precipitation-kinetics.git
cd npk-fertilizer-precipitation-kinetics
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m npk_precip.cli --out-dir results
```

## Repository Layout
```text
npk-fertilizer-precipitation-kinetics/
├── src/npk_precip/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Söhnel, O., & Garside, J. (1992). *Precipitation: Basic Principles and Industrial Applications*. Butterworth-Heinemann.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/npk-fertilizer-precipitation-kinetics`.
