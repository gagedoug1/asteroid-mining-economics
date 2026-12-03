# Evidence, assumptions and interpretation

## The four labels to use when discussing the project

1. **Retrieved record:** a value supplied by a successful external data request.
2. **Published evidence/context:** a referenced observation, experiment, technical
   report or concept, with its original scale and scope retained.
3. **Model assumption/stress:** a number chosen to explore behavior where evidence
   does not establish that mission's actual value.
4. **Derived output:** arithmetic conditional on all of the above.

Do not turn a class estimate into an assay, a concept into flight readiness,
a launch-cost forecast into a customer quote, or an avoided-import benchmark
into an established market price.

## Orbit and composition

The JPL endpoints can provide orbital elements, taxonomy, H, albedo and diameter,
when available. The source performs broad classification and can apply albedo-
based or curated mappings. Single-object lookup also has historical named and
generic fallbacks. An apparently plausible orbit on screen is not sufficient
evidence of a live lookup. Discover's population query and provenance fields
are more explicit, but still cannot infer a measured resource grade.

`KNOWN_PGM_DATA` is a legacy curated table containing literature/model/analog
values and source labels. Some console strings call these “real data”; that
wording is not an independent verification. Its confidence strings are not
statistical confidence intervals. Class priors (e.g., M=100 ppm or S=50 ppm)
are assumptions. Published sample analyses can be excellent evidence for that
sample while still not establishing the bulk grade of an entire asteroid.

## Launch economics

The stored current $7,000/kg rideshare figure is a dated market benchmark. Its
use at industrial support masses, different orbits, dedicated launches, unusual
integration requirements or high cadence is an extrapolation. The app does not
query provider pricing or model packaging/cadence/minimum-lot costs.

The 2030/2040 values ($1,600/$300 base; $700/$150 optimistic) and $20 extreme
case are scenarios. Historical learning-curve research motivates sensitivity,
but industry cost and customer price are different quantities. No forecast
date guarantees availability of a particular mining architecture. Stored
Starship readiness flags are a dated snapshot, not a live readiness assessment.

## Water recovery and markets

Hydrated minerals are not water by mass. The 80% mineral-content context must
not be interpreted as 80 wt% extractable water. The .03/.075/.12 water bracket
is a modeling range, not new laboratory measurements for every C-type.

Optical mining experiments support process investigation, not the chosen
industrial throughput, mining lifetime, equipment cost or campaign reliability.
Liberation/capture/uptime values are separate scenario inputs. Microwave evidence
is for free ice in lunar simulant; applying it to hydrated asteroid rock would
require separate physical justification. Midpoint collection/energy values
are scenarios, not exact universal laboratory constants.

Water prices and annual market capacities in the app are hypothetical destination
cases. No automated customer demand, offtake contract, water purity specification
or willingness-to-pay study is loaded. Lunar delivery contracts for cargo can
inform an import-cost benchmark without establishing the price or volume of
water that a customer will buy. Lunar-derived water is both a potential enabler
and a competitor to asteroid supply. Deep_Space pricing is highly speculative.

Zero Earth-return water value is a conservative no-buyer assumption, not a claim
that water has literally no terrestrial value. Conversely, putting a high space
price into a formula does not create an accessible market or a delivery leg.

## Metal prices and absorption

The Pt $1,806/oz central reference is dated September 2026. Low/high $1,500/
$2,900 cases are sensitivity values. Other metal prices are stored assumptions;
the app has no live spot feed or inflation conversion. The 220,500 kg/year Pt
denominator records a referenced near-term demand estimate, not permanent demand.

Above 1% annual share, 100/50/25% realization cases are deliberate stress tests.
They are not statistically fitted elasticities. The below-threshold inverse-
demand and time-recovery coefficients are also assumed. Other metal denominators
largely proxy production. An abrupt scenario-price switch can create a nonphysical
revenue discontinuity at the threshold; retain that limitation in interpretation.

## Spacecraft and operations

Equipment scaling, cargo structural fraction, base operations, development
amortization, reentry costs, fuel purchase prices, reliability, reusable fractions,
depot values and qualification delays are scenario/design proxies. A NASA report
about a related propulsion or asteroid-return concept does not validate these
chosen cost equations. Very cheap launch does not establish cheap mining equipment.

The physical constants/rocket equation are standard relationships; their use with
assumed dry mass and idealized burns still yields conditional estimates. The
electrical power check is necessary-but-not-sufficient and does not close the
spacecraft mass/power/thermal design.

## Biological processing, stages and logistics

The ISS bioleach study provides element-specific leached fractions from a small
L-chondrite experiment. It does not establish metallic-asteroid refinery yield,
kilotonne throughput, long-term culture survival, reagent recycling or economics.
The selected reactor batch capacity is a user assumption.

Technology-roadmap evidence supports separating functions and maturity from
demonstrated scale. The stage capacities/yields and qualification inputs are not
read from that report as proven industrial values. Hopping/rendezvous research
supports modeling a terminal-capture problem; it does not measure the app's
chosen success/recoverability probabilities or full cargo-transfer architecture.

## Ceres and correlated composition

The Ceres module is an isolated concept/sensitivity calculator. Its fixed abstract
references belong to specified delivery/sortie designs; they are not a new
spacecraft sized by the sliders. Its cost floor omits important costs and is
not an economic feasibility result. The 390 kg/day production basis, grade,
CAPEX, energy, life and electricity selections are assumptions, not demonstrated
Ceres operating data. The thermal concepts are not flown industrial systems.

Bennu/Ryugu/CI-like isotope affinities motivate an illustrative shared prior,
but do not measure the model's water covariance. Family/site sigmas and assumed
7.5% priors are not fitted from that paper. Sample percentiles are model outputs,
not confidence intervals on a newly measured resource inventory.

## Financial meaning

NPV depends strongly on the chosen cash-flow schedule and discount rate. Upfront
costs plus later annual sales are a convention, not a documented contract schedule.
Accounting profit, NPV and risk-adjusted NPV answer different questions. A
terminal asset value is neither extracted-product revenue nor guaranteed salvage.
The abandonment alternative is not a dynamic real-options valuation.

For presentation, say **“under the modeled assumptions”**, **“scenario”**, **“proxy”**
or **“screening estimate”** where appropriate. Avoid “proven profitable,” “NASA-
validated mine,” “guaranteed demand,” “optimized trajectory,” “live commodity
forecast,” or “measured asteroid water reserves” for the application's outputs.

## Source status

[SOURCES.md](SOURCES.md) records the source dictionary shipped with the app. Its
classification is the code's reference metadata, not a claim that every full
paper, every numerical coefficient or every API record has been independently
re-audited for this release. Preserve source dates and distinguish returned-sample,
simulant, concept/preprint, company announcement and modeling evidence.
