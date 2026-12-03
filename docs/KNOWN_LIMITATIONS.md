# Known limitations and beta-release boundaries

These limitations are part of the release description, not hidden implementation
details. Publishing this candidate as a research/portfolio beta is different from
claiming every view is an integrated, validated mission-design tool.

## Highest-impact interpretation issues

1. **No optimized trajectory or launch windows.** Circular-transfer approximations,
   heuristic e/i penalties and transfer-time factors replace ephemeris-based mission
   optimization. A display matching a named asteroid is not a Hayabusa2 replay.
2. **No closed spacecraft design.** Equipment masses, tug fraction, power-system
   costs and recovery throughput do not form an iterated mass/power/thermal design.
   The 40 kW lower-bound warning diagnoses one inconsistency; passing it is not certification.
3. **No established space-water market.** Nonzero water prices/capacities, especially
   local Deep_Space use, are hypothetical. No offtake agreements enter the model.
4. **Curated grade data are not all assays.** The source table mixes analog/model/
   literature values. Console wording can overstate its certainty. Broad taxonomy,
   moderate albedo or a mission source label does not establish a bulk PGM grade.
5. **Single-object lookup can silently fall back.** Failed/unrecognized lookups
   can return named historical approximations or a generic C-type orbit. Missing
   orbit fields also have defaults. Do not claim live retrieval from the result alone.

## Incomplete feature integrations

| Feature | Current limitation / safe interpretation |
| --- | --- |
| Compare tab | Uses chemical/default `return_architecture='none'`, not Discover's explicit delivery or Mission overrides |
| Sensitivity surface | Uses the helper default architecture; flat water revenue can reflect no delivery rather than physical insensitivity |
| ROI surface selector | Requests `ROI`, while engine returns `ROI_pct`; may fail. Choose NPV or total cost for now |
| Orbital map | Schematic markers, no epoch/true anomaly/orientation propagation; not actual positions or full asteroid orbits |
| Multi-target dashboard / CLI basics | Uses engine defaults with no explicit cargo-return architecture unless using the central engine directly |
| Capture comparison | Coefficient illustration, not four full reruns; can show operating savings and a mass-driver credit not used centrally |
| Standalone depot strategy | Legacy simplified conversion/avoided-supply proxy, not the integrated allocation and access constraint |
| Future-technology break-even shortcut | Replaces only part of transport cost; not a full future CAPEX/tug architecture rerun |
| PGM timeline/flooding | Separate market stress, not automatically coupled to the sequential reuse program; some labels use old production denominators |
| Sequential missions | Repeats saved unit economics with reuse, not growing aggregate market impact, concurrent fleets or refurbishment engineering |
| BEMR | Linearized current-unit-economics proxy, not the literature model's nonlinear solved break-even mass ratio |
| Terminal value displays | Headline/explicit diagnostics include it, while some bridges, sensitivities and accounting metrics are sales-only |
| Readiness/scale fields | Metadata, not an inferred risk/delay model; stage delay/cost must be entered explicitly |
| Composition samples | Separate prior samples, not a posterior grade estimate or NPV Monte Carlo |

These are documented rather than silently changed in this documentation release.

## Numerical, UI and operational edges

- PGM price realization switches at a 1% absorption threshold; its stress cases
  can produce discontinuities and non-monotonic total revenue.
- Unknown input names may be ignored by legacy sweeps; duplicate workbook names
  take the first match. Some percent/fraction normalization is ambiguous at 1.
- Confirmed in release review: with zero metal output, the separate repeated-
  delivery market warning divides its per-mission revenue by a zero baseline and
  can stop the results page. The main engine and break-even zero-revenue tests
  pass, but this diagnostic edge remains. Do not use a shutdown PGM case for a
  public demonstration until that guard is added. It was documented rather than
  silently modifying application code during this documentation-only release.
- Zero extraction energy means unspecified. Zero marginal electricity price
  does not establish adequate or free power. Depot capacity/scheduling is not closed.
- Ammonia needs a nitrogen chain outside water-only ISRU. Hydrogen NTP uses only
  the hydrogen fraction. Refueling cannot be credited without node access.
- Saved session results require a rerun after assumptions change; not every
  auxiliary chart is a persisted project state. Multi-mission settings/results
  should be recalculated if their inputs change.
- CSV cells can contain serialized dictionaries, infinity/NaN or display strings;
  they are not guaranteed normalized machine-readable experiment records.
- Local output names can overwrite previous runs and are not multi-user isolated.
  Some Plotly helpers invoke `fig.show()` as well as Streamlit display.
- Broad dependency minimums are not a tested compatibility matrix. Use the reviewed
  versions/Python 3.12 and report platform-specific differences.
- No authentication, usage limits, API-billing controls, formal uncertainty propagation,
  contract/legal/regulatory assessment, taxes, financing, insurance or schedule risk.

## What testing establishes

The 50 copied tests exercise selected formulas, controls, conservation, cash-flow
timing, branches, mocked query rendering and presentation regressions. The earlier
96-case comparison showed unchanged core numerical outputs through UI changes.
Neither exercise independently validates real-world assumptions or covers every
combination above. New CI is supplied but must pass on the actual GitHub runner
before claiming a GitHub-hosted build succeeded.

## Suggested next technical work

Unify architecture/settings propagation across Compare/visual/CLI helpers; make
fallback provenance explicit; correct legacy plot keys and zero-output edges;
align terminal-value views; couple mission scheduling and aggregate demand;
then add a trajectory/power/hardware sizing loop and independently sourced
resource/processing/demand calibration. These are a roadmap, not shipped features.
