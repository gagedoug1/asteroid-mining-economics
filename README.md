# Asteroid Mining Economics

A Python/Streamlit research application for exploring how mission architecture,
resource recovery, transport cost and market assumptions affect asteroid-resource economics.

**Author:** Gage Douglas — independent economics project.

**Status:** initial documented beta candidate (`v0.1.0-beta.1`). This is a
scenario-screening and learning tool, not a validated mine design, investment
recommendation, live commodity forecast or reproduction of a historical mission.

## What the project asks

Under a stated set of assumptions, what would a resource mission cost, how much
saleable product might it deliver, and what changes would most affect its economics?
The application connects simplified orbital screening, rocket-equation mass estimates,
engineering uncertainty and discounted cash flow. Its central purpose is to make
assumptions visible—not to establish that asteroid mining is profitable.

## Evidence is not the same as an assumption

| Category | Examples | Interpretation |
| --- | --- | --- |
| Retrieved records | Available orbital elements, taxonomy, diameter and albedo from JPL | Records can be incomplete; a spectral class is not a resource assay |
| Published context | Mission propulsion references, returned-sample studies, simulant experiments | Does not validate an industrial mining architecture or its scale |
| Explicit model assumptions | Equipment costs, grade priors, extraction throughput, water prices, demand capacities, reliability | Sensitivity inputs, not measured performance or contracted demand |
| Derived outputs | Propellant mass, recovered product, cost, revenue, NPV and BEMR proxy | Conditional on the preceding inputs and simplified equations |

The code also contains curated values and offline fallbacks. Their presence is
**not proof that the displayed target was successfully retrieved or measured**.
Read [Evidence and assumptions](docs/EVIDENCE_AND_ASSUMPTIONS.md) and
[Known limitations](docs/KNOWN_LIMITATIONS.md) before interpreting results.

## Features

- **Mission:** target lookup; launch-cost scenarios; chemical, SEP, hybrid and thermal
  concepts; raw/refined/cislunar/local-use architecture; capture methods; resource
  recovery; cargo-tug supply; power/time checks; costs, sales, NPV and risk-adjusted NPV.
- **Processing and infrastructure:** optical/free-ice microwave cases, element-specific
  metal recovery, optional bioleaching, stage yields and capacities, readiness metadata,
  qualification contingencies, transfer/capture losses, retry logistics and water-to-fuel allocation.
- **Financial diagnostics:** dated cash flows, terminal value, separate abandonment
  alternative, payback, discount sensitivity, linearized break-even and sequential reuse.
- **Result details:** cost shares, revenue/NPV bridge, PGM absorption, annual price
  scenarios, repeated-delivery market stresses, external shocks, refinery/capture/depot comparisons.
- **Discover:** live JPL population search, diameter estimation, observed/assumed
  composition policy, heuristic shortlist, baseline economic ranking and per-target provenance.
- **Compare:** manual target lists and presets, baseline comparisons and CSV download.
- **Visual tools:** two-variable surfaces, a schematic solar-system view and multi-target dashboard.
- **Ceres/composition:** isolated rocket/process sensitivities and reproducible shared-family
  composition sampling; neither silently changes the selected mission's central case.
- **Methods, sources and exports:** embedded guides, source registry, downloadable results,
  local CSV/HTML/PNG outputs from selected helpers, and optional AI-written explanations.

Some diagnostic/legacy tools do not share all Mission settings. The surface's ROI
option, a zero-output PGM diagnostic and schematic map have specific limitations. The complete behavior—including
those qualifications—is documented in the [Feature guide](docs/FEATURE_GUIDE.md).

## Run locally

Python **3.12** is the reviewed environment. From this folder on macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-reviewed.txt
python -m streamlit run app.py
```

The five root Python files must stay together. No OpenAI key or mining-input
workbook is required for the baseline application. Network access is needed for
live JPL requests. OpenAI explanations are optional and can incur API charges.

[Full setup and troubleshooting](docs/SETUP.md) ·
[First-run walkthrough](docs/WALKTHROUGH.md)

## Check the release

```bash
python scripts/check_release.py
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

The copied working application passed **50 offline calculation/presentation tests**
in the reviewed environment. Tests use mocked external lookups; they do not prove
live-service availability or validate real-world mission feasibility. The release
adds a reproducible offline example and basic publication checks without changing
the five application modules.

## Documentation

| Document | What it covers |
| --- | --- |
| [Setup](docs/SETUP.md) | Installation, optional credentials, files, running and troubleshooting |
| [Feature guide](docs/FEATURE_GUIDE.md) | Every page, control group, comparison, export and helper path |
| [Calculations](docs/CALCULATIONS.md) | Equations, units, implementation choices and financial timing |
| [Evidence and assumptions](docs/EVIDENCE_AND_ASSUMPTIONS.md) | What is observed, assumed, derived or speculative |
| [Source catalogue](docs/SOURCES.md) | References recorded in the application; not blanket validation |
| [Known limitations](docs/KNOWN_LIMITATIONS.md) | Incomplete integrations, edge cases and interpretation hazards |
| [Walkthrough](docs/WALKTHROUGH.md) | A transparent example and one-at-a-time sensitivity checks |
| [Developer guide](docs/DEVELOPMENT.md) | File responsibilities, tests and safe extension points |
| [GitHub publishing](docs/GITHUB_PUBLISHING.md) | Exact first-publication steps, repository contents and optional hosting |
| [Release checklist](docs/RELEASE_CHECKLIST.md) | Final security, licensing, functionality and presentation review |
| [Explaining the project](docs/EXPLAINING_THE_PROJECT.md) | Accurate explanations for interviews and technical conversations |

## Attribution and licensing

Use [CITATION.cff](CITATION.cff) for the author/title metadata, adding the actual
repository URL and release date after publication. Third-party references retain
their own rights. No research paper PDFs, private spreadsheets or API credentials
are bundled.

**No open-source license has been selected in this candidate.** Public visibility
does not by itself grant unrestricted reuse. Choose a license deliberately before
describing the project as open source; see the publishing checklist. No affiliation
or endorsement by NASA, JPL, the University of Michigan or cited authors is implied.
