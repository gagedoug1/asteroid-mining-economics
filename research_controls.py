"""Controls and guides for processing, logistics, finance and Ceres scenarios."""
import pandas as pd
from presentation import ui as st, money
from research_updates import WATER_PROCESSES, STAGES, BIOLEACH, ceres_scenario, correlated_composition_draws


def render_assumptions_guide():
    with st.expander('Guide to processing, logistics and financial assumptions'):
        st.markdown('''
### What this section changes
These are optional extensions to the main mission calculation, not a separate forecast.
Start with the neutral defaults, then vary one assumption at a time and rerun the mission.
The diagnostics show where product is lost, which capacity limits production, what extra
cost is added, and when sales cash arrives.

### Water processing
**Optical / hydrated minerals** uses the main liberation, vapor-capture and uptime controls.
Scheduled feed × bulk water fraction gives contained water. Liberation is the share released;
vapor capture is the share collected; uptime reduces output within the fixed campaign.
The capture-method retention factor applies separately. Hydrated-mineral fraction describes
the host rock and is not multiplied into bulk water abundance.

**Microwave / free ice** replaces optical liberation and vapor capture with one combined
collection fraction. It does not multiply both chains together. Its laboratory evidence is
for icy lunar simulant, not water chemically bound in an asteroid's minerals. The midpoint
collection and energy settings are scenarios, not a validated industrial asteroid process.
Extraction energy is kWh per kg collected water; electricity price converts it to extra
expense. A zero energy input means unspecified, while a zero electricity price means no
additional marginal electricity expense. Neither proves that power is free or adequately sized.

### Metal processing
Conventional recovery starts with total grade and element composition. An entered element
grade overrides only that element. Liberation, solution recovery and refining yield are
separate multiplicative steps. The optional ISS bioleach preset uses element-specific
laboratory leaching fractions; reactor batch mass and commercial scale are assumptions.
An unmeasured element is not assigned an invented bioleach yield.

### Production chain and readiness
Excavation, beneficiation, processing, purification, and storage/delivery form a chain.
Additional yields represent distinct losses after the main recovery calculation: leave them
at 100% unless another loss is intended. Capacities use final-product-equivalent kg/day,
not raw rock throughput. Blank means no capacity limit supplied; zero means no production.
The lowest binding capacity limits campaign output. Capacity stress cases vary one stage
while holding the rest fixed, so changing a nonbinding stage may not change output.

TRL describes technology maturity, while demonstrated scale describes how much has actually
been processed. Neither automatically changes NPV. Enter qualification days and contingency
cost explicitly: qualification tasks are assumed parallel, so the longest delay is used;
stage contingency costs add. Processing-success probability changes risk-adjusted NPV only.

### Surface-to-mothercraft logistics
Loading efficiency is a material loss. Transfer and capture are probabilities used to estimate
received product. After a missed capture, recoverability allows at most one further capture
attempt. The retry delay is probability-weighted, not added to every successful campaign.
Surface launch, terminal guidance and contingency delta-v add fuel/supply cost for the
attempted load; guidance equipment is an additional direct cost. These inputs are stress
assumptions, not a solved hopping trajectory or measured reliability.

### Water-to-propellant infrastructure
Allocated water is removed from sales. Conversion efficiency, storage duration and boiloff
determine retained fuel. Before losses, 1 kg water produces approximately 1/9 kg hydrogen
and 8/9 kg oxygen. Hydrogen-only propulsion cannot use the oxygen as hydrogen fuel.
The hydrogen energy setting is kWh per kg hydrogen, not per kg water. A return-fuel credit
requires compatible propulsion and access to a depot at the asteroid; a LEO or lunar depot
does not magically supply an asteroid departure burn. Infrastructure costs remain scenario proxies.

### Financial decision gates
All central-case costs are currently paid at investment time. Product sales arrive at each
sales-year end, starting one year after mission completion. Terminal value is an assumed
asset value at the end of sales and enters headline NPV once; it is not product revenue.
Prospecting cost, salvage and abandonment year describe a separate stop-now alternative,
not extra spending silently added to the continuing mission. Undiscounted payback uses the
dated product-sales cash flows; an absent payback means those receipts never recover cost.

### Electric propulsion check
The power/time diagnostic compares an ideal continuous-thrust energy lower bound with the
selected transfer duration. A failed check rejects that combination of cargo, power and time.
A passed check is necessary but not sufficient: solar-distance losses, low-thrust trajectory
geometry, tank/array sizing and other engineering constraints remain outside this calculation.
Changing diagnostic power does not resize hardware or change the mission's NPV.
''')


def render_research_options(resource_type, legacy_yield=0.6):
    options = {}
    render_assumptions_guide()
    with st.expander('Processing, logistics and financial assumptions', expanded=False):
        st.caption('Optional research scenarios. Processing and logistics change saleable mass, cost or timing. TRL and scale are descriptive metadata, not automatic probability multipliers.')
        st.caption('Electric propulsion check: 40 kW per cargo tug and 60% thruster efficiency are screening assumptions. These controls affect the feasibility warning, not an unmodeled power-system redesign or central NPV.')
        options['electric_propulsion_power_kw'] = st.number_input('Cargo tug thruster input power (kW)', min_value=0.1, value=40.0)
        options['electric_thruster_efficiency'] = st.slider('Cargo tug electric thruster efficiency (assumption)', 0.10, 1.0, 0.60, 0.05)
        if resource_type == 'C':
            options['water_process'] = st.selectbox('Water processing method', list(WATER_PROCESSES),
                format_func=lambda k: WATER_PROCESSES[k]['label'])
            microwave = options['water_process'] == 'microwave_free_ice'
            if microwave:
                st.warning('Lunar free-ice simulant evidence. Use only when free ice is an explicit target assumption; it does not calibrate hydrated-mineral extraction.')
                options['microwave_collection'] = st.number_input('Microwave collected fraction (evidence: 0.29–0.63)', 0.0, 1.0, 0.46, 0.01)
            options['water_energy_kwh_kg'] = st.number_input('Extraction kWh per kg collected water',
                min_value=0.0, value=5.5 if microwave else 0.0, step=0.5,
                help='Microwave study reports approximately 4–7 kWh/kg; 5.5 is a midpoint scenario, not a separate measurement. Zero for optical means unspecified, not free energy. Confirm the experiment mass basis before engineering scale-up.')
            options['electricity_usd_kwh'] = st.number_input('Electricity cost ($/kWh)', min_value=0.0, value=0.0, step=0.1,
                help='Enter an internally consistent marginal power cost. Zero leaves power CAPEX in the existing cost model; no new electricity OPEX is assumed.')
            options['refuel_at_asteroid'] = st.checkbox('Model a depot at the asteroid for the return burn', False,
                help='Explicit additional architecture assumption. LEO/cislunar depots cannot supply this burn without an unmodeled delivery leg.')
            options['propellant_conversion_efficiency'] = st.slider('Propellant processing efficiency', 0.0, 1.0, 0.89, 0.01)
            options['h2_energy_kwh_kg'] = st.number_input('Electrolysis + liquefaction kWh/kg H2', min_value=0.0, value=62.0, step=1.0,
                help='CERES concept anchor 50 + 12; sensitivity 45 / 62 / 90. Not kWh/kg water.')
            options['daily_boiloff_fraction'] = st.number_input('Daily cryogenic loss fraction', 0.0, 1.0, 0.0, 0.001, format='%.3f')
            options['storage_days'] = st.number_input('Propellant storage days', min_value=0.0, value=0.0)
        else:
            options['pgm_process'] = st.selectbox('PGM processing method', ['conventional', 'bioleach_iss'])
            if options['pgm_process'] == 'bioleach_iss':
                st.warning('ISS 19-day L-chondrite experiment, three replicates. Pt 0.29%, Pd 11.91%, Ru 19.29% leaching. Other yields unmeasured and set to zero; not validated for metallic asteroids.')
                options['bio_reactor_feed_kg'] = st.number_input('Feed per bioleach reactor batch (kg)', min_value=0.0, value=1000.0)
                options['bio_consumables_cost'] = st.number_input('Bioleach culture / thermal / separation consumables ($ per campaign)', min_value=0.0, value=0.0)
            st.caption('Blank elemental grade uses the existing total grade × composition ratio. Each measured grade overrides only that element. Downstream yields are separate assumptions.')
            rows = [{'Element': m, 'Grade ppm': None, 'Liberation': BIOLEACH.get(m, 0) if options['pgm_process'] == 'bioleach_iss' else legacy_yield,
                     'Solution recovery': 1.0, 'Refining yield': 1.0} for m in ('Pt', 'Pd', 'Rh', 'Ir', 'Os', 'Ru')]
            table = st.data_editor(pd.DataFrame(rows), hide_index=True,
                disabled=['Element', 'Liberation'] if options['pgm_process'] == 'bioleach_iss' else ['Element'],
                key='element_recovery_editor')
            options['element_grades_ppm'] = {r['Element']: float(r['Grade ppm']) for _, r in table.iterrows() if pd.notna(r['Grade ppm'])}
            for field, column in [('element_recoveries', 'Liberation'), ('solution_recovery', 'Solution recovery'), ('refining_yield', 'Refining yield')]:
                options[field] = {r['Element']: float(r[column]) for _, r in table.iterrows()}

        st.markdown('**Production chain**')
        st.caption('Capacities are final-product-equivalent kg/day including availability. Blank means unspecified/unlimited; zero means no production. Do not enter raw-feed capacity without converting it. Extra stage yields apply AFTER the main liberation/capture/uptime factors.')
        stages = st.data_editor(pd.DataFrame([{'Stage': s, 'Additional yield': 1.0,
            'Capacity kg/day': None, 'TRL': 0, 'Scale demonstrated': 'Unspecified',
            'Qualification days': 0.0, 'Contingency cost $': 0.0} for s in STAGES]),
            disabled=['Stage'], hide_index=True, key='production_chain_editor')
        options['stage_yields'] = {r['Stage']: float(r['Additional yield']) for _, r in stages.iterrows()}
        options['stage_capacities_kg_day'] = {r['Stage']: float(r['Capacity kg/day']) for _, r in stages.iterrows() if pd.notna(r['Capacity kg/day'])}
        options['stage_readiness'] = {r['Stage']: {'trl': int(r['TRL']), 'scale': r['Scale demonstrated'],
            'qualification_days': float(r['Qualification days']), 'contingency_cost': float(r['Contingency cost $'])}
            for _, r in stages.iterrows()}
        st.caption('Zero TRL means unknown. Qualification work is assumed parallel: the slowest stage delays first revenue; contingency costs sum. No empirical TRL-to-delay mapping is assumed.')
        options['scale_readiness'] = st.text_input('Integrated production-scale readiness', 'Unspecified')
        options['process_success_probability'] = st.slider('Processing / contamination-free campaign probability', 0.0, 1.0, 1.0, 0.01,
            help='Scenario input for the risk-adjusted NPV only. Collection/capture losses already reduce expected saleable mass and are not applied again here.')

        st.markdown('**Surface-to-mothercraft logistics**')
        st.caption('Probabilities are scenario assumptions. Hopping simulations require controlled terminal rendezvous; they do not establish a capture probability. Neutral defaults retain the existing case. Suggested capture stress cases: 0.50 / 0.80 / 0.95.')
        for field, label, default in [('loading_efficiency', 'Loading efficiency', 1.0), ('transfer_probability', 'Transfer success probability', 1.0),
                ('capture_probability', 'Capture success probability', 1.0), ('miss_recovery_probability', 'Recoverability after missed capture', 0.0)]:
            options[field] = st.slider(label, 0.0, 1.0, default, 0.01)
        options['replacement_time_days'] = st.number_input('Replacement / retry delay per campaign (days)', min_value=0.0, value=0.0)
        for field, label in [('surface_launch_dv_kms', 'Surface launch delta-v (km/s)'), ('terminal_dv_kms', 'Terminal guidance delta-v (km/s)'),
                             ('contingency_dv_kms', 'Logistics contingency delta-v (km/s)')]:
            options[field] = st.number_input(label, min_value=0.0, value=0.0, step=0.01)
        options['terminal_guidance_cost'] = st.number_input('Terminal navigation / capture equipment ($)', min_value=0.0, value=0.0)
        st.markdown('**Financial decision gates**')
        st.caption('Terminal value enters headline NPV once, at the end of sales. Prospecting and abandonment inputs describe a SEPARATE stop-now alternative, not additional central-case spending. All central-case costs remain upfront. Sales cash arrives at each sales-year end, starting one year after mission completion.')
        options['terminal_value'] = st.number_input('Terminal value at end of sales ($)', min_value=0.0, value=0.0)
        options['prospecting_cost'] = st.number_input('Capital committed at prospecting decision gate ($)', min_value=0.0, value=0.0)
        options['abandonment_salvage'] = st.number_input('Salvage if abandoned at that gate ($)', min_value=0.0, value=0.0)
        options['abandonment_year'] = st.number_input('Abandonment gate year from investment', min_value=0.0, value=1.0)
    return options


def render_research_results(result):
    with st.expander('Processing, logistics and financial diagnostics', expanded=False):
        for warning in result.get('Research_warnings', []):
            st.warning(warning)
        chain = result.get('Processing_chain', {})
        if result.get('Electric_power_time_screen'):
            st.markdown('#### Electric cargo-tug feasibility')
            rows = []
            for leg, values in result['Electric_power_time_screen'].items():
                rows.append({'Leg': leg.replace('_', ' ').capitalize(),
                    'Minimum burn time (years)': values['minimum_burn_years'],
                    'Transfer time (years)': values['available_transfer_years'],
                    'Input power (kW)': values['assumed_thruster_power_kw'],
                    'Minimum required power (kW)': values['required_power_kw_for_transfer_time'],
                    'Check': 'Within ideal power limit' if values['power_time_feasible'] else 'Incompatible power and time'})
            st.dataframe(pd.DataFrame(rows), hide_index=True)
        if result.get('Depot_details'):
            depot = result['Depot_details']
            st.markdown('#### Propellant processing')
            st.dataframe(pd.DataFrame([{'Measure': label, 'Result': value} for label, value in [
                ('Water allocated', f"{depot['water_input_kg']:,.0f} kg"),
                ('Fuel produced after storage', f"{depot['propellant_output_kg']:,.0f} kg"),
                ('Fuel used', f"{depot['usable_propellant_kg']:,.0f} kg"),
                ('Hydrogen processing energy', f"{depot['process_energy_kwh']:,.0f} kWh"),
                ('Processing duration', f"{depot['processing_days']:,.2f} days"),
                ('Allocated depot cost', money(depot['total_depot_cost']))]]), hide_index=True)
            st.caption('Depot throughput, storage and daily operating costs are scenario proxies. Processing energy is shown even when marginal electricity cost is zero; depot scheduling and hardware capacity require separate engineering design.')
        st.markdown('#### Production and delivery')
        st.dataframe(pd.DataFrame([{'Measure': label, 'Result': value} for label, value in [
            ('Capacity bottleneck', (chain.get('bottleneck') or 'No binding capacity specified').replace('_', ' ')),
            ('Lowest specified TRL', chain.get('weakest_trl') or 'Not specified'),
            ('Demonstrated scale', chain.get('scale_readiness', 'Not specified')),
            ('Extraction energy', f"{result.get('Processing_energy_kwh', 0):,.0f} kWh" if result.get('Research_options', {}).get('water_energy_kwh_kg', 0) else 'Not specified'),
            ('Expected product received', f"{result.get('Transfer_logistics', {}).get('received_fraction', 1):.1%}"),
            ('Avoided Earth launch mass', f"{result.get('Avoided_LEO_mass_kg', 0):,.0f} kg"),
            ('Net depot value', money(result.get('Net_depot_value', 0)))]]), hide_index=True)
        if chain.get('capacity_shocks'):
            st.markdown('#### Capacity stress cases')
            st.dataframe(pd.DataFrame(chain['capacity_shocks']).rename(columns={'stage': 'Stage', 'capacity_multiplier': 'Capacity multiplier', 'saleable_kg': 'Saleable product (kg)'}), hide_index=True)
        if result.get('Element_recovery_details'):
            st.markdown('#### Element recovery')
            st.dataframe(pd.DataFrame(result['Element_recovery_details']).T.rename(columns={
                'grade_ppm': 'Grade (ppm)', 'liberation': 'Liberation fraction',
                'solution_recovery': 'Solution recovery fraction', 'refining_yield': 'Refining yield',
                'saleable_kg': 'Saleable metal (kg)'}))
        d = result.get('Financial_diagnostics', {})
        st.caption(d.get('cost_timing_basis', ''))
        st.markdown('#### Cash-flow interpretation')
        first = d.get('first_sales_cashflow_year')
        payback = d.get('undiscounted_payback_year')
        st.dataframe(pd.DataFrame([{'Measure': label, 'Result': value} for label, value in [
            ('First sales receipt', f'Year {first:.2f}' if first is not None else 'No positive sales receipts'),
            ('Undiscounted payback', f'Year {payback:.2f}' if payback is not None else 'Not reached'),
            ('Capital before first sales', money(d.get('capital_before_first_revenue'))),
            ('NPV from product sales', money(d.get('npv_excluding_terminal'))),
            ('NPV including terminal value', money(d.get('npv_including_terminal'))),
            ('Abandonment alternative NPV', money(d['abandonment_npv']) if d.get('abandonment_npv') is not None else 'No abandonment case specified')]]), hide_index=True)
        if d.get('discount_timing_artifact'):
            st.warning('Higher discount rate improves the reported NPV because of cash-flow timing. This is not improved project economics.')
        st.markdown('#### Discount-rate sensitivity')
        st.dataframe(pd.DataFrame(d.get('discount_sensitivity', [])).rename(columns={'discount_rate': 'Discount rate', 'npv': 'NPV'}), hide_index=True)
        st.markdown('#### Present value accumulated by date')
        st.dataframe(pd.DataFrame(d.get('npv_by_gate', [])).rename(columns={'year': 'Year from investment', 'npv_to_date': 'Cumulative present value'}), hide_index=True)


def render_ceres_and_composition(launch_price):
    with st.expander('Guide to Ceres and composition scenarios'):
        st.markdown('''
### Why Ceres is separate
Ceres is a main-belt dwarf planet. This tool explores a water-production node and an ideal
thermal-propulsion burn; it does not replace the asteroid selected on the Mission page.
The underlying concept is not a flight-proven mine, a priced water market, or a complete
trajectory/power/mass design. Changing these controls does not change central-case NPV.

### Reading the controls and results
- **Delta-v** is the single-burn velocity change used in the ideal rocket equation.
- **Isp** measures exhaust performance in seconds. Larger Isp needs less propellant for the same delta-v.
- **Ideal wet/dry ratio** is exp(delta-v / (Isp × standard gravity)), using matching m/s units.
  Dry mass here includes whatever payload and hardware must remain after the burn; this tool does not size them.
- **Water grade** determines feed needed for the chosen extractable-water output. A lower grade
  requires more rock; it does not automatically redesign mining equipment or change its CAPEX.
- **Throughput multiplier** scales a 390 kg/day scenario water-production rate. This reference
  is a model input, not a demonstrated Ceres plant. Feed required is water output divided by grade.
- **Hydrogen process energy** is kWh per kg hydrogen. Water divides into approximately 1/9 hydrogen
  and 8/9 oxygen by mass before losses. Energy per day divided by 24 gives average process power.
- **CAPEX and operating life** allocate investment over assumed lifetime water production.
  The capital-plus-energy floor adds only that allocation and the entered electricity expense.
  It excludes mining/extraction equipment redesign, maintenance, financing, delivery and profit.
  It is not a sale price or full levelized delivered-water cost.

### Fixed concept references versus calculated outputs
The preprint abstract's 220 t launch-mass reference and approximately 61% refueling reduction
describe particular, separate architecture cases. They are displayed as fixed references,
not recalculated when these controls move. Multiplying 220 t by your selected launch price
only gives a launch-spend illustration, not total mission cost or avoided cost.

### Shared composition uncertainty
The separate sample button applies a shared lognormal family multiplier plus independent
site multipliers to assumed 7.5% water priors for Bennu and Ryugu. Family sigma controls
shared uncertainty; site sigma controls local variation. The table shows 5th, 50th and 95th
percentiles, not lower/base/upper measured grades. These sigmas are not fitted to isotope
measurements. Sampling is reproducible and does not feed a Monte Carlo NPV calculation.

### A useful way to experiment
First hold delta-v fixed and compare Isp; then hold Isp fixed and vary delta-v. Separately
halve the grade to see feed requirements rise, or double throughput to see the investment
allocation per kg fall while average process power rises. Do not treat the latter as free
scale-up: plant cost and equipment requirements are held fixed in this isolated calculator.
''')
    with st.expander('Ceres-only concept and shared composition uncertainty', expanded=False):
        st.caption('Separate exploratory tools; these do not change the selected asteroid’s central case. Ceres is a main-belt dwarf planet, not a near-Earth mission preset. The ideal rocket ratio excludes staging and trajectory losses; the process cost is a lower bound, not water price or profitability.')
        dv = st.select_slider('Ceres one-way delta-v case (km/s)', [10.2, 12.0, 14.1], value=12.0)
        isp = st.selectbox('Ceres thermal concept Isp (s)', [390, 500, 900], index=2)
        grade = st.selectbox('Ceres extractable water grade (assumption)', [0.05, 0.10, 0.20], index=1, format_func=lambda v: f'{v:.0%}')
        capex = st.selectbox('Ceres node CAPEX ($)', [250e6, 750e6, 2000e6], index=1, format_func=money)
        uptime = st.selectbox('Ceres throughput multiplier', [0.5, 1.0, 2.0], index=1)
        energy = st.selectbox('Ceres H2 process kWh/kg', [45, 62, 90], index=1)
        life = st.number_input('Ceres node operating life (years; assumption)', min_value=1.0, value=10.0)
        power_price = st.number_input('Ceres electricity cost ($/kWh; assumption)', min_value=0.0, value=0.0)
        scenario = ceres_scenario(launch_price, dv, isp, grade, capex, throughput=390 * uptime, h2_energy=energy, node_life_years=life, electricity_usd_kwh=power_price)
        st.markdown('#### Calculated Ceres scenario')
        st.dataframe(pd.DataFrame([{'Measure': label, 'Result': value} for label, value in [
            ('Ideal single-burn wet/dry ratio', f"{scenario['ideal_single_burn_wet_dry_ratio']:,.2f}×"),
            ('Propellant per kg delivered dry mass', f"{scenario['ideal_propellant_per_delivered_dry_kg']:,.2f} kg/kg"),
            ('Water output', f"{scenario['water_kg_day']:,.2f} kg/day"),
            ('Feed required', f"{scenario['feed_kg_day']:,.2f} kg/day"),
            ('Hydrogen before losses', f"{scenario['h2_kg_day_before_losses']:,.2f} kg/day"),
            ('Oxygen before losses', f"{scenario['oxygen_kg_day_before_losses']:,.2f} kg/day"),
            ('Hydrogen processing energy', f"{scenario['hydrogen_processing_kwh_day']:,.2f} kWh/day"),
            ('Average hydrogen process power', f"{scenario['average_hydrogen_process_power_kw']:,.2f} kW"),
            ('Capital-plus-energy floor', f"${scenario['capital_plus_energy_floor_usd_per_water_kg']:,.2f}/kg water" if scenario['capital_plus_energy_floor_usd_per_water_kg'] is not None else 'No production')]]), hide_index=True)
        reference = scenario['fixed_abstract_reference']
        st.markdown('#### Fixed preprint references')
        st.dataframe(pd.DataFrame([{'Reference': label, 'Value': value} for label, value in [
            ('900 s concept delivering 35 t: launch mass', f"{reference['900s_35t_payload_leo_mass_kg']:,.0f} kg"),
            ('Reported sortie launch-mass reduction with refueling', f"Approximately {reference['reported_sortie_refueling_reduction_approx']:.0%}"),
            ('220 t reference × selected launch price', money(reference['reference_launch_spend_at_selected_price']))]]), hide_index=True)
        st.caption('The fixed 220 t delivery reference and approximately 61% sortie refueling reduction are separate claims in the preprint abstract, not recomputed mission outcomes. Delta-v/Isp change the ideal rocket ratio; grade changes feed required; CAPEX/lifetime/throughput change the capital cost floor; H2 energy changes power demand. The unsupported 556 t baseline and 6.3× launch-price water value have been removed.')
        f = st.slider('Family uncertainty sigma (assumption)', 0.0, 1.0, 0.20, 0.05)
        s = st.slider('Site uncertainty sigma (assumption)', 0.0, 1.0, 0.15, 0.05)
        if st.button('Sample Bennu / Ryugu shared composition priors'):
            import numpy as np
            draws = correlated_composition_draws({'Bennu': 0.075, 'Ryugu': 0.075}, family_sigma=f, site_sigma=s)
            st.dataframe(pd.DataFrame({name: np.quantile(v, [0.05, 0.5, 0.95]) for name, v in draws.items()}, index=['5%', '50%', '95%']))
            st.caption('Bulk water mass fraction. Shared family draws avoid treating Bennu and Ryugu as independent evidence. Sigmas are not fitted to isotope measurements.')
