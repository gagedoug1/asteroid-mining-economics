# Calculation reference

This documents the **implemented equations**, not a statement that all coefficients
or mission architectures are empirically validated. Function names refer to
`asteroid_main_driver.py` unless another module is named. Display rounding does
not alter stored values. Monetary inputs are USD scenarios with no automatic
inflation/base-year reconciliation, tax, debt or exchange-rate treatment.

## Units and conventions

| Quantity | Internal convention |
| --- | --- |
| Feed, dry mass, cargo, fuel, product | kg |
| Grade | ppm by mass; water parameter is percentage points, converted to fraction |
| Orbit semimajor axis | AU; not Earth-to-target distance |
| Eccentricity / yield / probability | Dimensionless fractions |
| Inclination | Degrees before trigonometric conversion |
| Delta-v | km/s at function interface; ×1,000 for rocket equation |
| Isp | Seconds; standard gravity = 9.80665 m/s² |
| Operations | kg/day, days converted using 365.25 days/year |
| Energy / power | kWh / kW |
| Discount rate | Annual fraction; 0.10 means 10% |
| Sale prices | Water USD/kg; metals USD/troy oz |

`get_param()` uses the first matching name. Avoid duplicate workbook parameters.
For feed, the main engine accepts `Targeted Regolith Mass (kg)` or `Targeted Mined
Regolith`; both mean kg. No magnitude-based tonnes conversion remains.

## 1. Orbit and delta-v screening

`calculate_delta_v_breakdown(a,e,i)` uses r1=1 AU and r2=a AU, treating each as
a circular-orbit radius for a simplified transfer. With solar gravitational
parameter μ=1.327×10¹¹ km³/s² and AU=1.496×10⁸ km:

$$a_t=(r_1+r_2)/2,\quad v_j=\sqrt{\mu/r_j},\quad
v_{t,j}=\sqrt{\mu(2/r_j-1/a_t)}.$$

It computes absolute departure/arrival speed differences. Additional heuristic
penalties are:

$$\Delta v_i=2v_2\sin(i/2),\qquad \Delta v_e=0.5ev_2.$$

Each leg equals departure difference + arrival difference + half of those
penalties. Outbound and return are assumed equal; round trip is their sum.
This is not a Lambert solution, launch-window search or integrated plane-change
optimization. Eccentricity/inclination penalties are screening approximations.

## 2. Time and equipment mass

`calculate_mission_timeline()` uses an idealized half-transfer period per leg:

$$T_{leg}=0.5[(1+a)/2]^{3/2}\quad\text{years}.$$

Each leg is multiplied by the selected propulsion profile's assumed transfer-time
factor. Effective mining rate is input rate × capture-method throughput multiplier.
Mining time is scheduled feed / effective rate / 365.25. Logistics expected delay
and the longest parallel qualification delay are added separately. Sales occur
later, not during mining. No waiting for a return window is solved.

The mining craft's equipment dry-mass proxy is:

$$m_{plant}=1000(F/10^6)^{0.5},\quad
m_{capsule}=100(F/10^6)^{0.3},\quad
m_{craft}=(m_{plant}+m_{capsule})k_{method,mass}.$$

F is scheduled feed in kg. These are design assumptions, not a hardware bill of
materials. A 50 m net-capture scenario does not establish that a large named
asteroid can be moved wholesale by this craft.

## 3. Rocket-equation propulsion and initial costs

`calculate_propulsion_mass()` works backward through chemical/electric segments
so later fuel is carried through earlier burns:

$$m_{before}=m_{after}\exp(1000\Delta v/(I_{sp}g_0)),\quad
m_{fuel}=m_{before}-m_{after}.$$

Chemical uses 450 s; SEP 2,600 s. Hybrid divides delta-v 25/75%, not mass or power
25/75%. Thermal concept profiles use 390/500/900 s. The function does not solve
finite thrust, tankage, electrical power, radiation shielding or staging.

`compute_deltav_costs()` calculates mining-craft wet mass for the round trip,
Earth launch at wet mass × selected launch price, chemical fuel purchase at the
profile's fuel price, and electric fuel purchase at an assumed $3,000/kg. Launch
and fuel purchase are separate terms. Operations are:

$$C_{ops}=C_{base,ops}(1+\Delta v_{roundtrip}/10)k_{transfer,time}.$$

This is a cost proxy, not annual staffing multiplied by full mission duration.
The initial reentry proxy is $10M×(craft dry mass/1,000)^0.4×profile multiplier;
a selected bulk-return architecture later replaces the main reentry term.

## 4. Cargo tug and return transport

`calculate_bulk_return_transport()` returns no cargo transport for `none`.
Raw mode carries feed F; product modes carry offered water plus recovered metals.

Tug dry mass is max(1,000 kg, 10% cargo). The return rocket equation acts on
cargo+tug dry mass, using return delta-v × destination factor (Earth 1,
cislunar .70, local use 0). The outbound support load is tug dry mass + Earth-
supplied return fuel; its outbound rocket equation adds carriage fuel.
**Asteroid cargo itself is not charged an Earth launch fee.**

Costs comprise launched support wet mass × launch price, fuel purchase on both
legs, an architecture vehicle-CAPEX proxy, 5% of that CAPEX × max(1, return years)
for operations, and Earth reentry where applicable:

$$C_{entry}=25\text{M}+2500\,m_{cargo}^{0.75}.$$

The bulk-entry equation is a separate proxy from the mining-craft profile.
Earth raw/refined, cislunar and local-use vehicle CAPEX are assumptions, not quotes.
Local-use mode still budgets local hardware; zero destination delta-v is not zero
infrastructure cost. Other engineering/supply-chain legs are not fully solved.

## 5. Electric power/time lower bound

`electric_power_time_screen()` uses electric propellant, exhaust velocity
ve=Isp×g0, efficiency η and constant available thruster input power P:

$$E=\frac{m_p v_e^2}{2\eta},\qquad T_{burn,min}=E/P.$$

Joules are converted to kWh. The app compares each cargo-tug leg's minimum burn
time with its selected transfer time. The default diagnostic is 40 kW and η=.60.
It ignores solar-distance loss and trajectory geometry, so a passed check is not
sufficient. A failed check identifies an incompatible case. The check does not
resize hardware, change NPV or automatically repair the timeline.

## 6. Water, process energy and capacity

`calculate_saleable_water()` in optical mode computes:

$$W_{contained}=Ff_w,\quad
W_{collected}=Ff_w L C U k_{method}.$$

L=liberation, C=vapor capture, U=uptime. Method retention is recovery multiplier ×
retained-product fraction, bounded to [0,1]. Hydrated-mineral abundance is not in
this equation. Uptime is an output loss within fixed scheduled-feed campaign time.

For 2M kg, water=.075, L=.70, C=.75, U=.95, standard method gives 74,812.5 kg.
The net case's .98 retention gives 73,316.25 kg. These are arithmetic checks,
not a measured Ryugu mine yield.

Microwave/free-ice mode replaces L×C with one collection fraction q:

$$W=Ff_w qU k_{method}.$$

It does not multiply optical and microwave collection chains. The laboratory
evidence is for icy lunar simulant, not hydrated-mineral industrial extraction.

`research_updates.production_chain()` applies extra stage yields:

$$W_{potential}=W\prod_s y_s,\quad
W_{output}=\min(W_{potential},\min_s(capacity_s\times days)).$$

Capacities are final-product-equivalent kg/day including availability; omitted
means unlimited and zero means stopped. TRL/scale text is descriptive only.

Extraction energy uses collected water × capacity-bound processing factor ×
specific kWh/kg; downstream purification losses do not retroactively erase
extraction energy. Extra electricity expense is energy × entered $/kWh. Zero
specific energy means unspecified, not a physically free process.

## 7. Metal recovery and bioleach scenario

For each element j, `element_recovery()` computes:

$$M_j=F_{processed}(g_j/10^6)L_jS_jR_j.$$

Default elemental grades split total ppm using Pt .45, Pd .30, Rh .10, Ir .08,
Os .04, Ru .03. Explicit grades override only their elements. S/R are solution
recovery/refining fractions. Method retention, extra chain losses/capacity and
received fraction apply afterward. Grades sum to no more than feed mass.

Optional bioleaching uses laboratory leached fractions Pt .0029, Pd .1191,
Ru .1929; unmeasured Rh/Ir/Os yields are zero in that preset, not guessed.
Processed feed is capped at reactor batch kg × floor(campaign days/19), no
larger than scheduled feed. Batch scale, consumables and downstream recovery
are independent assumptions. Nineteen days does not validate industrial throughput.

## 8. Loading, transfer, capture and retry

`transfer_logistics()` uses loading ℓ, transfer probability t, capture probability
c, missed-capture recoverability r and retry days d:

$$f_{received}=\ell t[c+(1-c)rc],\qquad
E[delay]=t(1-c)rd,\qquad E[attempts]=1+t(1-c)r.$$

There is at most one recovery/capture retry, no unlimited retry credit. These
are expected values for a one-batch abstraction, not a reliability simulation.
Surface/terminal/contingency delta-v sum. The logistics rocket equation acts on
the attempted product load; fuel is multiplied by expected attempts and its
Earth supply includes outbound carriage costs. Added navigation equipment is
a direct cost. Probabilities are not independently measured by the hopping paper.

## 9. Water markets

`calculate_water_revenue_by_destination()` divides offered water by whole sales
years and assumed annual market capacity, producing share x. Realized price is
base × competition factor except the explicit lunar-surface price-case branch.
The saturation multiplier is 1 through x=.5, 1−.4(x−.5) for .5<x≤1, and .8/x
above 1. Revenue is total offered kg × adjusted price. This continuous stress
curve is not fitted demand and does not constitute a purchase commitment.

The main architecture constrains destination: Earth raw/refined or no return
uses zero-value Earth water; cislunar uses lunar orbit; local use uses Deep_Space.
The nonzero local-use market is especially speculative. Other catalogued
destinations are price-only contexts unless their delivery architecture is added.
The water-price multiplier changes realized sales value, not physical demand.

## 10. PGM markets

`calculate_pgm_revenue_with_market_impact()` sells element mass evenly over
n=max(1,ceil(sales years)) years. Annual element output / market denominator
is the absorption ratio. Pt denominator is 220,500 kg in the static reference;
other denominators largely proxy annual production rather than independently
established demand. Prices are stored inputs, not live commodity feeds.

Above 1% share, price is the selected 100%, 50% or 25% of reference. These are
stress cases, not empirical elasticity estimates. At/below 1%, price multiplier
is `(1+share×time_factor)^(1/elasticity)`, bounded between .20 and 1. The assumed
time factor is 1 in year 1, .7 in years 2–3, .4 in years 4–5 and .2 afterward.
The threshold switch can create a discontinuity in scenario value; do not treat
it as observed market microstructure or extrapolate a calibrated price response.

Element revenue sums mass per year × (1,000/31.1034768) troy oz/kg × realized
USD/oz. The central engine uses this conversion; some display helpers retain
rounded 32.15. Platinum low/base/high reference inputs are 1,500/1,806/2,900
USD/oz; other element prices and composition ratios remain model assumptions.

The repeated-delivery market chart recalculates supply within one sales horizon.
The external shocks directly multiply element revenue. Neither is a solved
worldwide equilibrium nor automatically integrated into sequential reuse NPV.

## 11. Capital, capture, refinery and depot cost proxies

`calculate_spacecraft_capex()` selects a tier and equipment scale
`s=clamp(sqrt(F/2,000,000), .5, 2)`. Mining, processing, storage, power and
consumables scale; bus/propulsion are largely fixed. Development charges apply
through a configured amortization count. `Total_capex` includes some development/
consumables entries; it is not a strict accounting-only fixed-asset definition.

Reusable value sums hardware cost × each category's reusable fraction.
Direct `mission_number>1` can credit that value; the separate sequential tool
instead applies its own reusable-share fraction to the saved eligible value.
Neither is a refurbishment or lifetime-damage model.

Capture throughput/retention/mass and success coefficients are assumed. Main
capture additions are net CAPEX, laser CAPEX plus power-system proxy, or mass-
driver initial/per-mission cost. The central model deliberately gives no automatic
95% mass-driver fuel discount. Legacy comparison helpers still illustrate such
a credit and operating-time savings; they are not fully integrated reruns.

Without the optional orbital refinery, raw-Earth processing cost is $50M +
$10,000 per feed tonne. With it, facility CAPEX is divided by expected missions
and operations charged over an assumed operating period. Return cargo and reentry
are ultimately selected by the bulk architecture. These broad costs are not
vendor quotations; avoid combining incompatible raw/processed interpretations.

Water-to-fuel allocation takes fraction a out of W: offered water=(1−a)W.
At conversion efficiency ηp, steam fuel≈aWηp; electrolysis produces H2≈aWηp/9
and O2≈8aWηp/9. Hydrogen-only NTP uses the H2 fraction, not the oxygen mass.
Storage retention is `(1−daily_loss)^storage_days`; usable fuel is capped at
the compatible return requirement, and surplus is not credited as displaced fuel.

Depot cost proxy is amortized CAPEX + processing days×$50,000 + hydrogen energy
expense + output/storage-capacity×$5M. Selected database annual-OPEX/lifetime
metadata are not all used in this formula. Main avoided Earth supply is bounded
by actual modeled launch/fuel charges and requires a compatible asteroid node.
The selected LEO/cislunar depot hardware values remain a proxy if used there.

## 12. Cash flow, NPV, risk, payback and terminal value

`refresh_financial_diagnostics()` preserves element-specific annual sales and
their timing, including after a display price multiplier. All total modeled
cost C is paid at year 0; sales Rk occur at T+k for k=1…n. With discount r and
terminal asset value V at T+n:

$$PV_{sales}=\sum_{k=1}^n\frac{R_k}{(1+r)^{T+k}},\qquad
NPV=PV_{sales}+\frac{V}{(1+r)^{T+n}}-C.$$

`Discounted_revenue` is sales-only PV. Accounting profit is gross sales−C;
ROI is that profit/C; margin is profit/gross sales, with guarded denominators.
Those accounting metrics exclude terminal asset value. Some older bridge/
comparison displays also exclude terminal value, so inspect the explicit
terminal-inclusive diagnostics rather than treating every plot as the same total.

Risk-adjusted NPV is p×(PV sales+PV terminal)−C, where p is capture technical-
success scenario × process-success scenario. This is a crude all-or-nothing
scenario weighting with no risk-specific cost timing; it is not an empirically
estimated mission success probability, insurance quote or full Monte Carlo model.

Payback is the first modeled product-sales date at which undiscounted cumulative
receipts recover upfront cost. It excludes terminal value and is not interpolated.
First sales date is T+1 if revenue is positive; it is not proof of positive net
operating cash flow with separately scheduled expenditure. Discount sensitivity
and cumulative-date tables use sales-only flows.

The separate abandonment alternative is `−prospecting_cost + salvage/(1+r)^gate_year`.
It does not remove/add amounts from continue-project NPV. The model does not
perform a dynamic real-options optimization or infer a rational gate probability.

## 13. Linearized break-even measures

BEMR proxy uses PV sales per returned cargo kg at current unit economics:
`break_even_return_mass=C/(PV_sales/current_returned_cargo)`, divided by combined
modeled craft+tug dry mass. It excludes terminal value and does not recompute
cost, grade, saturation or hardware at larger mass. Zero sales gives infinity.

The break-even UI separately computes cost reduction and hypothetical required
nominal sales at the current discount schedule. Percentage growth from zero is
undefined; the absolute target presumes a new sale stream, not a real customer.
Its launch-only and future-technology shortcuts omit some architecture changes;
they are sensitivities, not vehicle-optimized break-even solutions.

## 14. Sequential missions

Mission j starts at sj=(j−1)T. First cost is C; later costs are C−u×eligible
reusable value. Costs discount at sj and that mission's sales at sj+T+k.
Terminal value is realized once after the final mission's sales. The displayed
operational duration is NT; the last sales cash can arrive at NT+n.

The tool repeats saved unit economics, not new targets or a shared-demand
optimization. Sales from earlier missions can overlap later operations. It is
not a concurrent fleet/scheduling model and does not combine its reuse path
with the separate market-flooding chart automatically.

## 15. Ceres and composition tools

`research_updates.ceres_scenario()` is isolated from Mission economics. Ideal
rocket ratio uses exp(1,000 delta-v/(Isp×g0)). Water output is 390 kg/day ×
throughput multiplier; feed is output/grade. H2 and O2 are output/9 and 8output/9.
Daily hydrogen process energy is H2×specific energy; average kW is kWh/day /24.

Capital-plus-energy floor per water kg is
`CAPEX/(daily_water×365.25×operating_life) + H2_kWh_per_kg/9×electricity_price`.
There is no extraction/maintenance/financing/delivery margin or equipment redesign.
Fixed preprint abstract references (220 t delivery case and ~61% sortie reduction)
are separate, architecture-specific concepts—not recomputed outputs.

`correlated_composition_draws()` uses mean-one lognormal family and site factors,
each parameterized with μ=−σ²/2. Related named Bennu/Ryugu/CI-like cases share
the family draw; site draws are independent; resulting grades are clipped to [0,1].
The UI samples assumed .075 priors with seed 42 and displays quantiles. Sigmas
are not fitted to laboratory covariance and the samples do not generate NPV draws.

## 16. Shortlist, surfaces and maps

Discover's score is `(15−delta_v)×10 + (3−a)×20 + type_bonus + min(ppm/10,20)`.
Type bonus is 50 for M/X, 30 for S, 10 for C. It is a heuristic, not expected
profit or probability. After filtering/shortlisting, actual economic screening
sorts the selected cases by NPV. H-derived diameter is `1329/sqrt(albedo)×10^(−H/5)` km.

Sensitivity runs take a Cartesian product of requested matching DataFrame
parameters, run the default engine baseline, pivot by the two values and plot.
The orbital map draws schematic markers rather than propagating orbital elements
to an epoch. Do not use it for spatial proximity, transfer windows or rendezvous.
