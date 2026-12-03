"""October 2/9/16 research scenarios; experimental anchors are not forecasts.

Mass is kg, energy is kWh, delta-v is km/s, time is years unless named otherwise.
Unmeasured losses, capacities, covariance and costs remain explicit user inputs.
"""
import math
import numpy as np

WATER_PROCESSES = {
    'optical_hydrated_minerals': {'label': 'Optical / hydrated minerals',
        'collection': None, 'energy': None},
    'microwave_free_ice': {'label': 'Microwave / free ice (lunar simulant)',
        'collection': (0.29, 0.46, 0.63), 'energy': (4.0, 5.5, 7.0)},
}
BIOLEACH = {'Pt': 0.0029, 'Pd': 0.1191, 'Ru': 0.1929}
STAGES = ('excavation', 'beneficiation', 'processing', 'purification', 'storage_delivery')
READINESS_GATES = ('orbital_payload_delivery', 'ship_recovery', 'ship_reflight',
                  'booster_operational_reuse', 'orbital_propellant_transfer',
                  'customer_price_observed')


def fraction(value, name):
    value = float(value)
    if not math.isfinite(value) or not 0 <= value <= 1:
        raise ValueError(f'{name} must be a finite fraction from 0 to 1')
    return value


def production_chain(product_kg, days, options):
    """Cap a fixed campaign using final-product-equivalent kg/day capacities.

Yield losses are additional to upstream liberation/collection; uptime is already
accounted for upstream. Capacity inputs must include their own availability.
    """
    if not math.isfinite(product_kg) or product_kg < 0 or not math.isfinite(days) or days < 0:
        raise ValueError('Product and processing days must be finite and non-negative')
    yields = options.get('stage_yields', {})
    efficiencies = {s: fraction(yields.get(s, 1), s) for s in STAGES}
    potential = product_kg * math.prod(efficiencies.values())
    capacities = options.get('stage_capacities_kg_day', {})
    caps = {}
    for stage in STAGES:
        capacity = float(capacities.get(stage, math.inf))
        if math.isnan(capacity) or capacity < 0:
            raise ValueError('Stage capacity must be non-negative')
        caps[stage] = capacity * days if math.isfinite(capacity) else math.inf
    bottleneck = min(caps, key=caps.get)
    output = min(potential, caps[bottleneck])
    shock_cases = []
    for stage in STAGES:
        if math.isfinite(caps[stage]):
            for factor in (0.5, 0.75, 1.25, 1.5):
                changed = dict(caps, **{stage: caps[stage] * factor})
                shock_cases.append({'stage': stage, 'capacity_multiplier': factor,
                                    'saleable_kg': min(potential, min(changed.values()))})
    readiness = options.get('stage_readiness', {})
    trl = [int(v['trl']) for v in readiness.values() if 1 <= v.get('trl', 0) <= 9]
    return {'input_product_kg': product_kg, 'saleable_kg': output,
            'yield_before_capacity_kg': potential,
            'factor': output / product_kg if product_kg else 0,
            'bottleneck': bottleneck if output < potential else None,
            'capacity_shocks': shock_cases, 'stage_readiness': readiness,
            'weakest_trl': min(trl) if trl else None,
            'scale_readiness': options.get('scale_readiness', 'Unspecified')}


def transfer_logistics(options):
    loading = fraction(options.get('loading_efficiency', 1), 'Loading efficiency')
    transfer = fraction(options.get('transfer_probability', 1), 'Transfer probability')
    capture = fraction(options.get('capture_probability', 1), 'Capture probability')
    recover = fraction(options.get('miss_recovery_probability', 0), 'Miss recovery probability')
    # At most one recovery attempt, explicitly declared. No infinite retry credit.
    received = loading * transfer * (capture + (1 - capture) * recover * capture)
    retry_days = nonnegative(options.get('replacement_time_days', 0), 'Retry delay')
    # Expected delay for the explicitly modeled one-batch campaign.
    delay = transfer * (1 - capture) * recover * retry_days
    dv = sum(nonnegative(options.get(k, 0), k) for k in
             ('surface_launch_dv_kms', 'terminal_dv_kms', 'contingency_dv_kms'))
    return {'received_fraction': received, 'delay_days': delay,
            'expected_attempts': 1 + transfer * (1 - capture) * recover,
            'delta_v_kms': dv, 'capture_probability': capture,
            'evidence': 'Capture probabilities and delta-v are user stress assumptions'}


def element_recovery(feed_kg, total_grade_ppm, ratios, legacy_yield, options):
    process = options.get('pgm_process', 'conventional')
    grades = options.get('element_grades_ppm', {})
    recoveries = options.get('element_recoveries', {})
    result = {}
    for metal, ratio in ratios.items():
        grade = float(grades.get(metal, total_grade_ppm * ratio))
        if not math.isfinite(grade) or grade < 0:
            raise ValueError('Element grades must be finite and non-negative')
        liberation = (BIOLEACH.get(metal, 0) if process == 'bioleach_iss'
                      else recoveries.get(metal, legacy_yield))
        liberation = fraction(liberation, metal + ' liberation')
        solution = fraction(options.get('solution_recovery', {}).get(metal, 1),
                            metal + ' solution recovery')
        refining = fraction(options.get('refining_yield', {}).get(metal, 1),
                            metal + ' refining yield')
        result[metal] = {'grade_ppm': grade, 'liberation': liberation,
                         'solution_recovery': solution, 'refining_yield': refining,
                         'saleable_kg': feed_kg * grade / 1e6 * liberation * solution * refining}
    if sum(d['grade_ppm'] for d in result.values()) > 1e6:
        raise ValueError('Element grades cannot exceed the feed mass')
    return result


def correlated_composition_draws(targets, samples=1000, family_sigma=0.20,
                                 site_sigma=0.15, seed=42):
    """Shared lognormal family multiplier, independent site residuals.

No measured covariance is asserted. Input water_fraction is a fraction, not %.
Bennu/Ryugu/CI-like targets share one draw; unrelated targets do not.
    """
    rng = np.random.default_rng(seed)
    family = rng.lognormal(-family_sigma**2 / 2, family_sigma, samples)
    result = {}
    for name, grade in targets.items():
        shared = family if any(s in name.lower() for s in ('bennu', 'ryugu', 'ci-like')) else rng.lognormal(-family_sigma**2 / 2, family_sigma, samples)
        site = rng.lognormal(-site_sigma**2 / 2, site_sigma, samples)
        result[name] = np.clip(float(grade) * shared * site, 0, 1)
    return result


def nonnegative(value, name):
    value = float(value)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f'{name} must be finite and non-negative')
    return value


def ceres_scenario(launch_price, delta_v=12.0, isp=900, water_grade=0.10,
                   capex=750e6, throughput=390, uptime=1, h2_energy=62,
                   node_life_years=10, electricity_usd_kwh=0):
    """Independent ideal-rocket/process sensitivities, not a CERES mission solver.

    The published launch-mass comparison is a fixed reference, never recalculated
    from incomplete stage/payload assumptions or applied to a near-Earth target.
    """
    for name, value in [('launch price', launch_price), ('delta-v', delta_v),
                        ('CAPEX', capex), ('H2 energy', h2_energy),
                        ('electricity price', electricity_usd_kwh)]:
        nonnegative(value, name)
    if not math.isfinite(isp) or isp <= 0 or not math.isfinite(throughput) or throughput <= 0 or not 0 < water_grade <= 1 or not math.isfinite(node_life_years) or node_life_years <= 0:
        raise ValueError('Invalid CERES scenario')
    uptime = fraction(uptime, 'Ceres uptime')
    output = throughput * uptime
    annual_output = output * 365.25
    # Ideal single burn; no staging, tanks, gravity losses or launch departure.
    exponent = delta_v * 1000 / (isp * 9.80665)
    if exponent > 700:
        raise ValueError('Unbounded ideal rocket mass ratio')
    ratio = math.exp(exponent)
    daily_energy = output / 9 * h2_energy
    return {'delta_v_kms': delta_v, 'isp_s': isp, 'node_capex': capex,
            'water_grade': water_grade, 'water_kg_day': output,
            'feed_kg_day': output / water_grade,
            'h2_energy_kwh_kg': h2_energy,
            'ideal_single_burn_wet_dry_ratio': ratio,
            'ideal_propellant_per_delivered_dry_kg': ratio - 1,
            'h2_kg_day_before_losses': output / 9,
            'oxygen_kg_day_before_losses': output * 8 / 9,
            'hydrogen_processing_kwh_day': daily_energy,
            'average_hydrogen_process_power_kw': daily_energy / 24,
            'capital_plus_energy_floor_usd_per_water_kg': (capex / (annual_output * node_life_years)
                + h2_energy / 9 * electricity_usd_kwh) if annual_output else None,
            'fixed_abstract_reference': {'900s_35t_payload_leo_mass_kg': 220000,
                'reported_sortie_refueling_reduction_approx': 0.61,
                'reference_launch_spend_at_selected_price': 220000 * launch_price},
            'evidence': 'CERES preprint abstract, not flight evidence. Its delivery and refueled-sortie comparisons are different cases; no absolute 556 t baseline or 6.3x import parity is inferred. Cost floor excludes extraction, maintenance, financing and transport.'}


def cashflow_diagnostics(result, year_revenues=None, options=None):
    """Use explicit dated cash flows; retain the existing upfront-cost convention."""
    options = options or {}
    n = max(1, int(math.ceil(result.get('Sales_period_years', 1))))
    start = float(result.get('Total_mission_years', 0))
    revenues = [result['Gross_revenue'] / n] * n if year_revenues is None else list(year_revenues)
    rate = result['Discount_rate']
    if not math.isfinite(rate) or rate <= -1:
        raise ValueError('Discount rate must exceed -100%')
    flows = [{'year': 0.0, 'cashflow': -result['Total_cost'], 'kind': 'Upfront expenditure'}]
    flows += [{'year': start + i + 1, 'cashflow': r, 'kind': 'Product sale'} for i, r in enumerate(revenues)]
    terminal = nonnegative(options.get('terminal_value', 0), 'Terminal value')
    terminal_year = start + len(revenues)
    def npv(r):
        return sum(f['cashflow'] / (1 + r)**f['year'] for f in flows)
    cumulative = 0
    payback = None
    gates = []
    for flow in flows:
        cumulative += flow['cashflow']
        if cumulative >= 0 and payback is None:
            payback = flow['year']
        gates.append({'year': flow['year'], 'npv_to_date': sum(
            f['cashflow'] / (1 + rate)**f['year'] for f in flows if f['year'] <= flow['year'])})
    sensitivity = [{'discount_rate': r, 'npv': npv(r)} for r in (0.12, 0.20, 0.30)]
    abandonment_cost = max(0, float(options.get('prospecting_cost', 0)))
    salvage = max(0, float(options.get('abandonment_salvage', 0)))
    gate_year = max(0, float(options.get('abandonment_year', 1)))
    return {'cashflows': flows, 'npv_excluding_terminal': npv(rate),
            'npv_including_terminal': npv(rate) + terminal / (1 + rate)**terminal_year,
            'terminal_value': terminal, 'undiscounted_payback_year': payback,
            'first_positive_operating_cashflow_year': next((f['year'] for f in flows if f['cashflow'] > 0), None),
            'first_sales_cashflow_year': next((f['year'] for f in flows if f['cashflow'] > 0), None),
            'capital_before_first_revenue': result['Total_cost'],
            'npv_by_gate': gates, 'discount_sensitivity': sensitivity,
            'discount_timing_artifact': any(b['npv'] > a['npv'] for a, b in zip(sensitivity, sensitivity[1:])),
            'abandonment_npv': (-abandonment_cost + salvage / (1 + rate)**gate_year)
                if abandonment_cost else None,
            'cost_timing_basis': 'All modeled costs paid upfront; operating timing is not separately estimated'}
