# Complete feature guide

The six tabs share the selected launch/cost scenario, but **not every helper
inherits the saved Mission inputs**. This guide describes the current behavior,
including incomplete integrations. [Calculations](CALCULATIONS.md) gives equations.

## 1. Mission

### Target and architecture

Enter a JPL-recognizable name/number/designation. The single-target lookup supplies
available orbit/taxonomy/albedo fields, with curated and generic fallbacks when
retrieval fails. Resource classes are broad C water or M/S/X metal scenarios,
not guarantees of composition. Spectral ambiguity and target representativeness matter.

Choose a launch-cost scenario. Stored options are current $7,000/kg, 2030 base
$1,600/kg, 2030 optimistic $700/kg, 2040 base $300/kg, 2040 optimistic $150/kg,
and an extreme $20/kg case. They also select other cost coefficients/CAPEX tiers.
The current value is a dated rideshare benchmark applied as a simplifying proxy;
the other values are modeled scenarios, not provider commitments.

Propulsion options are chemical (450 s), SEP (2,600 s), hybrid (25% chemical/75%
SEP delta-v), steam (390 s), ammonia thermal (500 s), and hydrogen NTP (900 s).
The thermal options are concepts. Isp alone does not establish power, fuel-chain,
vehicle or trajectory feasibility. SEP/hybrid transfer-time factors and added
CAPEX are explicit assumptions.

Delivery choices: none, Earth raw regolith, Earth refined products, cislunar
products, and local in-space use. They determine cargo mass, return velocity
factor, reentry and additional vehicle cost. Cislunar means the implemented
lunar-orbit proxy; lunar-surface and Mars landing legs are not solved. Earth
water value defaults to zero, and no delivery receives no water sales credit.

Capture choices: standard landing/mining, gravity-tractor-plus-net concept,
directed-energy mining and mass driver. Their coefficients affect throughput,
retention, equipment proxies, capital and technical-success scenarios. The net
case has a 10–100 m scenario-body applicability range. Its diameter input is
not automatically a JPL-validated subtarget on a large named asteroid.

### Resource and operations controls

- Scheduled feed is a fixed kg campaign capacity before downtime losses, not
  an automatically available or excavatable reserve.
- Mining rate changes campaign duration. Capture-method throughput multiplies it.
- Water abundance determines contained water. Hydrated-mineral fraction is
  descriptive only and is deliberately not another water multiplier.
- Optical liberation, vapor capture and uptime are separate factors. Uptime
  reduces output during the fixed campaign; it does not also extend duration.
- Metal grade is ppm by mass; recovery is a fraction. Bulk inferred composition
  and assumed relative PGM abundances are not spectroscopic assays.

The Financial tab inside advanced controls exposes discount rate, platinum
price band, absorption stress, lunar-surface price-case context and a water-price
multiplier. The lunar-surface case has no central-case effect when the selected
architecture delivers elsewhere. A price multiplier is a what-if realized price,
not new evidence of demand.

Infrastructure controls add an optional orbital refinery and its amortization
mission count. Water-to-propellant allocation removes water from sales and adds
the selected depot proxy. Real return-fuel credits additionally require the
explicit asteroid-depot assumption and compatible propulsion. Raw return plus
orbital refining is resolved to refined cargo with a warning; raw return does
not also extract fuel at the asteroid.

### Processing, logistics and financial assumptions

The embedded guide explains each group. These controls are active only when
advanced assumptions are included in the run.

| Group | Controls and behavior |
| --- | --- |
| Water process | Optical chain or a separate microwave/free-ice combined collection fraction; energy per collected water kg and marginal electricity price |
| Element recovery | Per-element grade override, liberation, solution capture and refining; optional 19-day bioleach batch scenario with specified reactor batch mass and consumables |
| Production chain | Excavation, beneficiation, processing, purification and storage/delivery yields and final-product-equivalent capacities |
| Readiness | TRL and scale report metadata; maximum parallel qualification delay; summed contingencies |
| Process reliability | Multiplies revenue in risk-adjusted NPV, not nominal product output/NPV |
| Logistics | Loading, transfer, capture and one missed-capture recovery attempt; expected delay, delta-v components and guidance equipment cost |
| Fuel production | Conversion efficiency; H2 energy; daily storage loss and duration; explicit depot-at-asteroid switch |
| Cash-flow gates | Terminal asset value, separate prospecting/abandonment/salvage alternative |
| Electric tug check | Assumed thruster input power/efficiency affects a lower-bound feasibility diagnostic, not automatic hardware resizing or NPV |

Blank stage capacity means unspecified/unlimited; zero means shutdown. Capacity
must already be expressed in final-product-equivalent kg/day including availability.
Extra yields are distinct losses after the primary collection chain. Do not
double-count the same downtime or capture loss in multiple inputs.

### Mission results and diagnostics

Run the mission after edits. Read NPV, risk-adjusted NPV, accounting ROI, duration
and delta-v together. The profile distinguishes mining-craft wet/dry mass ratio
from cargo-tug mass. Timeline rows separate transfer, mining and other delays.
The cost breakdown is the authoritative accounting sum; a small summary panel
does not necessarily list every cost category.

Recovered water, offered sale water, fuel allocation, usable fuel and surplus are
separate. Offered volume is not a contract. Tug fuel is separate from mining-craft
fuel. A failed electric power/time screen makes the candidate architecture
incompatible even if a conditional financial output is favorable. A passed screen
does not validate the trajectory.

Diagnostics show binding capacity, stage stresses, readiness metadata, extraction
energy, received fraction, element recovery, depot details, first sales receipt,
payback, capital before sales, terminal-inclusive and sales-only NPV, abandonment
alternative, discount sensitivity and cumulative discounted sales balances.

The BEMR is a **linearized proxy** at current unit economics, not a reproduced
nonlinear break-even solution or the published paper's full architecture model.
Architecture-specific 1.8/4.5 km/s warnings are conditional literature screening
references, not hard exclusions or new optimized trajectories.

### Break-even and repeated missions

The break-even section estimates cost/revenue changes while holding other
assumptions fixed. With zero revenue, a percentage increase is undefined; an
absolute target can be shown under a hypothetical new sales stream. It does not
create a buyer. The future-technology shortcut swaps only part of transport cost;
it is not the same as rerunning every architecture/CAPEX assumption.

The sequential multi-mission tool takes mission count and reusable share of
eligible CAPEX. It discounts each mission's cost at its start; sales follow after
its completion. It reports mission-by-mission balances and elapsed mission
operations. It does not automatically recalculate market absorption across the
program, add fleet concurrency or carry out refurbishment engineering.

Optional AI prose explains supplied numbers. It does not obtain new scientific
data, fix a failed physical check, or make unimplemented features real.

## 2. Result details

This tab uses the saved Mission result for cost shares, market interpretation,
profit/margin and the gross-sales-to-NPV bridge.

For water it shows offered quantities, destination values and a hypothetical
alternative-price comparison. That comparison excludes the different delivery
legs and must not be read as a free relocation of sales to Mars/lunar markets.

For metals it shows element mass, revenue, price impact and market share, then:

- An annual price timeline: a coded assumption about low-share price adjustment,
  not an observed recovery forecast. Above the threshold, the selected fixed
  100/50/25% realization stress applies instead.
- A repeated-delivery market stress: puts multiple identical outputs into the
  same sales horizon to recalculate absorption. This is not the sequential reuse
  program. Some labels use older production denominators; see limitations.
- External shock cases (EV demand, hydrogen, substitution, new mine, supply crisis):
  direct element-revenue multipliers, not a structural equilibrium demand model.
  They do not rewrite saved Mission NPV.

Refinery comparisons estimate raw versus product-return processing/reentry and
facility costs; capture comparisons show method coefficient scenarios, not four
complete independently solved missions. Legacy comparison helpers can include
credits absent from the central model. The standalone depot strategy similarly
uses a simplified fuel proxy and is not proof that return fuel can be delivered
to the right location. Use the central architecture and its warnings for
integrated screening. Cost-scenario comparisons are separate reruns using the
input DataFrame and selected forwarding options, not live launch quotes.

## 3. Discover

Discover queries the JPL population using semimajor-axis, eccentricity and
inclination bounds and a record scan limit. It then filters modeled round-trip
delta-v, class and minimum diameter locally, deduplicating by SPK-ID.

Missing diameter can be estimated from absolute magnitude and observed/assumed
albedo. Untyped objects can receive an explicit speculative class when estimation
is enabled. X-complex bodies with moderate observed albedo can be admitted as
possible M candidates; that is not a metallic composition measurement.

Candidates are first shortlisted using a coded accessibility/proximity/resource
score. The chosen top N then receive a baseline economic screen and NPV sort.
The shortlist is not an exhaustive global profitability optimization.

The screen uses chemical propulsion, standard mining, C-to-lunar-orbit or metal-to-
Earth-refined delivery, and the separately loaded resource baseline. It does not
inherit custom Mission sliders or processing options. The selected cost scenario
is shared. Expand exact assumptions to inspect feed, grade, mining rate, discount,
sales period, class, diameter basis and return architecture.

The NPV bar chart and delta-v scatter visualize those scenario outputs. Bubble
size means semimajor axis—not resource mass/confidence. Highest-ranked negative
NPV means least negative in that shortlist, not profitable. CSV export retains
numeric results/provenance; it is preferable to copying rounded display text.

## 4. Compare

Manual mode accepts one name per line. Presets offer Near-Earth, Metallic,
Sample Return and Mixed groups. The app retrieves and loads each target, runs a
baseline, and shows successful count, favorable-NPV count, best NPV, average
delta-v/duration, a results table, comparison charts and CSV.

**Important:** this path currently calls the engine's defaults, including
`return_architecture='none'` and chemical propulsion. It is not the same baseline
as Discover or the customized Mission page, and it is not complete cargo-delivery
economics. Inspect that omission rather than comparing its NPV as though
architectures were identical. Individual lookup failures may fall back silently.

## 5. Visual tools

### Two-variable sensitivity surface

Select a target, two distinct supported parameter names, comma-separated numeric
values and an output metric. The helper runs the Cartesian product, pivots the
results and draws a rotatable Plotly surface, with local CSV/HTML output.
It loads its own baseline and uses default delivery/propulsion, not custom Mission
architecture. A water-revenue surface can therefore be flat under no delivery.
Unrecognized parameters may not be varied. The UI's `ROI` option does not match
the engine's `ROI_pct` output key in this version; use `NPV_net` or `Total_cost`
until that integration is corrected. Surface height is not a probability/confidence.

### Orbital map

Plots a unit Earth orbit, schematic Earth at (1,0,0) and asteroid markers using
semimajor axis and inclination. It does **not** propagate true anomaly, node,
periapsis orientation or observation epoch; asteroid marker x=a, y=0 and
z=a×sin(i) is only a schematic. It is not a real position map, orbit reconstruction,
launch-window tool or ephemeris. Label it as a schematic in presentations even
though the legacy chart title says positions.

### Multi-asteroid dashboard

Produces panels for NPV, delta-v, cost versus revenue and mission duration plus
local HTML. It also calls the engine default baseline with no cargo-return
architecture. It is an exploratory legacy view, not an alternate implementation
of the Mission/Discover architecture selection.

## 6. Methods and data

Includes cost-component explanations, cost scenarios, stored grade/source labels,
quick-start definitions, resource classes, tips, source links and propulsion/return
assumptions. Stored grade confidence labels are legacy metadata, not an independent
assay audit. Historical snapshots and dated reference prices do not auto-update.

## 7. Separate Ceres and composition tools

Ceres controls vary single-burn delta-v, concept Isp, extractable-water grade,
node CAPEX, a 390 kg/day scenario throughput multiplier, H2 energy, operating life
and electricity expense. Outputs are ideal mass ratio, feed/water/H2/O2 quantities,
process energy/power and a capital-plus-energy floor. This is not full delivered
water cost or a bankable selling price. Fixed preprint abstract comparisons remain
separate; moving the sliders does not recompute those vehicle designs.

The Bennu/Ryugu sample button applies a shared lognormal family multiplier and
independent site multipliers to assumed water priors. It displays percentiles,
uses a reproducible seed, and does not propagate those draws into main NPV. The
covariance/sigmas are assumptions, not measured isotope-derived water uncertainty.

## 8. Exports, Python interface and presentation

- Mission/Discover/Compare downloads use CSV. Nested dictionaries can be serialized
  as text cells rather than normalized tables. Preserve input settings separately.
- Screening, batch, sensitivity and plotting helpers also write to `results/`;
  filenames may overwrite previous runs. Figures can call `fig.show()` and open
  another viewer. These are not a durable multi-user results database.
- Driver Python helpers expose single/all-scenario analysis, batch runs, parameter
  sweeps, PGM/timeline/cost plots and dashboards. They are documented in the
  [developer guide](DEVELOPMENT.md), with their default-architecture limitations.
- `presentation.py` formats currency, prose, native metrics and wrapped tables.
  Formatting/rounding does not change underlying numerical results. Read-only
  cards/tables replace spreadsheet-style viewers; downloads retain the raw data.
- Session state holds a saved Mission result and selected diagnostic results;
  it is not a project file or database. Re-run after edits and verify the active
  result rather than assuming every helper inherited the same state.
