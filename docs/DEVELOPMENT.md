# Developer and file guide

## Application files

| File | Responsibility |
| --- | --- |
| `app.py` | Streamlit tabs, widgets, session-state saved results, comparisons and export buttons |
| `asteroid_main_driver.py` | Source/assumption dictionaries, data loaders, lookup, economics, propagation, costs, diagnostics and legacy analysis/plot helpers |
| `research_updates.py` | Stage capacity/yield, element recovery, expected logistics, Ceres, shared priors and cash-flow calculations |
| `research_controls.py` | Research settings, embedded guides and formatted diagnostic views |
| `presentation.py` | Display-only cleaning, dedented/escaped prose, original native metrics and wrapped result tables/cards |

The release does not refactor or alter those five files. New files are supporting
documentation, tests/CI configuration, templates and publication utilities.
`SOURCE_MANIFEST.json` records their hashes; the release checker verifies them.

## Direct engine use: explicit architecture

Prefer an explicit central-engine call over a legacy wrapper when architecture
matters. The offline script is a complete, network-free example.

```python
from asteroid_main_driver import load_asteroid_inputs, compute_economics_enhanced

inputs = load_asteroid_inputs('C')  # built-in baseline unless a local workbook exists
result = compute_economics_enhanced(
    inputs, 'Fixed research scenario', 'C', 1.19, 0.191, 5.9,
    cost_scenario='current', propulsion_architecture='solar_electric',
    return_architecture='cislunar', capture_method='standard',
    water_destination='Lunar_Orbit', research_options={},
)
assert result  # errors in this wrapper can be printed and return an empty dict
```

The orbital arguments above are supplied assumptions, not a data request.
The module can initialize an optional AI client on import; the engine call
itself does not request AI prose. A different helper may do so.

## Helper inventory

| Functions | Scope |
| --- | --- |
| `query_jpl_asteroid_population`, `find_profitable_asteroids` | Population retrieval, filters, estimates and heuristic shortlist |
| `classify_asteroid_sbdb`, `parse_sbdb_data_enhanced` | Single-object classification plus fallbacks |
| `load_asteroid_inputs`, `get_param` | Workbook/baseline loading and named parameter access |
| `quick_screen_analysis` | Explicit chemical C-cislunar / metal-Earth-refined economic screen and local CSV |
| `calculate_delta_v_breakdown`, `calculate_mission_timeline` | Simplified orbit/time screening |
| `calculate_propulsion_mass`, `compute_deltav_costs`, `calculate_bulk_return_transport` | Rocket mass and cost proxies for mining craft/tug |
| `electric_power_time_screen` | Ideal electric energy lower-bound feasibility diagnostic |
| `calculate_saleable_water`, `calculate_pgm_revenue_with_market_impact` | Recovery arithmetic / element revenue and absorption stress |
| `calculate_spacecraft_capex`, refinery/capture/depot helpers | Equipment and infrastructure cost assumptions; compare functions are often illustrative |
| `refresh_financial_diagnostics`, `calculate_bemr`, `analyze_breakeven` | Sales schedule, NPV, linearized BEMR and break-even sensitivities |
| `compute_multi_mission_economics` | Sequential saved-case repetition with reusable eligible capital |
| `interpret_results_ai`, `generate_breakeven_ai_summary` | Optional API-generated prose, not authoritative calculations |
| `analyze_asteroid`, `analyze_all_scenarios`, `batch_run` | Legacy Python convenience analysis, outputs and optional prose; default cargo-return omission applies |
| `multi_sensitivity_run`, `plot_3d_sensitivity_surface` | Parameter Cartesian product, CSV and interactive surface; no Mission-state inheritance |
| `plot_orbital_map_3d`, `plot_multi_asteroid_dashboard`, `plot_profitability_heatmap_interactive` | Schematic/map and exploratory multi-target views |
| `plot_pgm_breakdown`, `plot_mission_timeline`, `plot_cost_scenarios` | Local matplotlib figures from supplied results |
| `show_examples` | Prints legacy examples when the driver is executed directly |

Read [Known limitations](KNOWN_LIMITATIONS.md) before treating a helper as a full
integrated workflow. The ROI surface key mismatch, default architecture and map
schematic are especially important.

## Testing and CI

```bash
python scripts/check_release.py
python -m unittest discover -s tests -v
python scripts/run_demo.py
```

Existing tests cover selected conservation, unit conversion, recovery, propulsion,
power, cost sums, cash flows, markets and control wiring. Streamlit AppTest uses
mocked external queries and no AI calls. New CI runs those commands on Python
3.12. It does not exercise live services, paid APIs, all OS/rendering combinations,
complete source validity or every legacy feature.

If changing a calculation: add a hand-check/regression first, record units and
evidence, preserve mass/cost/sales consistency, test zero/no-market/binding-capacity
cases, and update the relevant documentation. Do not patch financial outputs
only in the UI without refreshing the dated sales/NPV diagnostics.

If changing application source intentionally, update `SOURCE_MANIFEST.json` with
`python scripts/check_release.py --update-manifest` after review. A changed hash
is a reminder to re-review, not proof that the changed code is wrong or right.

No new remote repository, credentials, billing account or deployment is created
by this package. The workflow becomes active only after you publish it to GitHub.
