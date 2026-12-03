"""Offline formula, conservation and control-wiring regressions. No API calls."""
import math
import unittest
import pandas as pd
import asteroid_main_driver as m
from research_updates import (production_chain, transfer_logistics, ceres_scenario,
    correlated_composition_draws, cashflow_diagnostics, element_recovery, STAGES)


def run_case(kind='C', params=None, **kwargs):
    inputs = {'Targeted Mined Regolith': 2_000_000, 'Mining Rate (kg/day)': 2000,
              'Bulk Water Abundance': 7.5, 'Water Liberation Yield': .7,
              'Water Vapor Capture Efficiency': .75, 'Water Processing Uptime': .95}
    inputs.update(params or {})
    options = dict(propulsion_architecture='solar_electric', return_architecture='cislunar')
    options.update(kwargs)
    return m.compute_economics_enhanced(pd.DataFrame({'Parameter': list(inputs),
        'Value': list(inputs.values())}), '162173 Ryugu', kind, 1.19, .191, 5.9, **options)


class FormulaTests(unittest.TestCase):
    def test_water_hand_calculation(self):
        r = m.calculate_saleable_water(2e6, .075, .7, .75, .95)
        self.assertAlmostEqual(r['saleable_water_kg'], 74812.5)
        self.assertAlmostEqual(r['effective_recovery_fraction'], .49875)

    def test_water_boundaries_and_invalid(self):
        self.assertEqual(m.calculate_saleable_water(100, 1, 1, 1, 1)['saleable_water_kg'], 100)
        for args in [(-1, .1, 1, 1, 1), (100, .1, math.nan, 1, 1), (100, .1, 1, 1, 1, 1.05)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                m.calculate_saleable_water(*args)

    def test_rocket_equation(self):
        r = m.calculate_propulsion_mass(1000, 4, 'solar_electric')
        isp = m.PROPULSION_ARCHITECTURES['solar_electric']['electric_isp_s']
        self.assertAlmostEqual(r['wet_mass_kg'], 1000 * math.exp(4000 / (9.80665 * isp)))
        self.assertAlmostEqual(r['wet_mass_kg'] - 1000, r['propellant_mass_kg'])

    def test_zero_delta_v_and_zero_feed_timeline(self):
        self.assertEqual(m.calculate_delta_v(1, 0, 0), 0)
        self.assertEqual(m.calculate_mission_timeline(1, 0, 0)['mining_operations_years'], 0)

    def test_invalid_orbit(self):
        for values in [(0, 0, 0), (1, 1, 0), (1, 0, math.nan)]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                m.calculate_delta_v(*values)

    def test_power_time_lower_bound(self):
        r = m.electric_power_time_screen(1000, 1)
        expected = 1000 * (2600 * 9.80665)**2 / (2 * .6 * 40000) / (365.25 * 86400)
        self.assertAlmostEqual(r['minimum_burn_years'], expected)
        self.assertAlmostEqual(m.electric_power_time_screen(1000, 1, power_kw=80)['minimum_burn_years'], expected / 2)

    def test_tug_carries_its_return_fuel_outbound(self):
        r = m.calculate_bulk_return_transport(2e6, 100, 4, 'earth_raw', 'solar_electric', outbound_delta_v_kms=3)
        ret = m.calculate_propulsion_mass(2.2e6, 4, 'solar_electric')
        out = m.calculate_propulsion_mass(200000 + ret['propellant_mass_kg'], 3, 'solar_electric')
        self.assertAlmostEqual(r['earth_launch_mass_kg'], out['wet_mass_kg'])
        self.assertAlmostEqual(r['electric_propellant_mass_kg'], ret['propellant_mass_kg'])
        self.assertAlmostEqual(r['vehicle_launch_cost'], out['wet_mass_kg'] * 7000)

    def test_saturation_continuity(self):
        cap = m.WATER_MARKET_BY_DESTINATION['Lunar_Orbit']['annual_market_capacity_kg']
        a = m.calculate_water_revenue_by_destination(cap, 0, 'Lunar_Orbit', 1)
        b = m.calculate_water_revenue_by_destination(cap * 1.000001, 0, 'Lunar_Orbit', 1)
        self.assertAlmostEqual(a['total_revenue'], b['total_revenue'])

    def test_pgm_exact_stress_and_timing(self):
        d, revenue = m.calculate_pgm_revenue_with_market_impact(0, 2, absorption_case='half', element_masses={'Pt': 5000})
        self.assertAlmostEqual(d['Pt']['market_absorption_ratio'], 2500 / m.PGM_MARKET_DEMAND_KG['Pt'])
        self.assertAlmostEqual(d['Pt']['adjusted_price_per_oz'], d['Pt']['base_price_per_oz'] * .5)
        self.assertAlmostEqual(revenue, sum(v['revenue'] for v in d.values()))


class ResearchTests(unittest.TestCase):
    def test_every_stage_yield_and_capacity(self):
        for stage in STAGES:
            with self.subTest(stage=stage):
                self.assertEqual(production_chain(100, 10, {'stage_yields': {stage: .5}})['saleable_kg'], 50)
                self.assertEqual(production_chain(100, 10, {'stage_capacities_kg_day': {stage: 2}})['saleable_kg'], 20)
                self.assertEqual(production_chain(100, 10, {'stage_capacities_kg_day': {stage: 0}})['saleable_kg'], 0)

    def test_no_nan_zero_day_campaign(self):
        self.assertEqual(production_chain(0, 0, {})['saleable_kg'], 0)

    def test_capture_retry_expected_value(self):
        r = transfer_logistics({'loading_efficiency': .9, 'transfer_probability': .8,
            'capture_probability': .5, 'miss_recovery_probability': .25, 'replacement_time_days': 10})
        self.assertAlmostEqual(r['received_fraction'], .9 * .8 * (.5 + .5 * .25 * .5))
        self.assertAlmostEqual(r['delay_days'], .8 * .5 * .25 * 10)
        self.assertEqual(transfer_logistics({'replacement_time_days': 10, 'capture_probability': 0})['delay_days'], 0)

    def test_ceres_all_scenario_inputs(self):
        a = ceres_scenario(7000)
        cases = [('delta_v', 14.1, 'ideal_single_burn_wet_dry_ratio'),
                 ('isp', 390, 'ideal_single_burn_wet_dry_ratio'),
                 ('water_grade', .2, 'feed_kg_day'),
                 ('capex', 1e9, 'capital_plus_energy_floor_usd_per_water_kg'),
                 ('throughput', 780, 'capital_plus_energy_floor_usd_per_water_kg'),
                 ('h2_energy', 90, 'average_hydrogen_process_power_kw'),
                 ('node_life_years', 20, 'capital_plus_energy_floor_usd_per_water_kg'),
                 ('electricity_usd_kwh', 1, 'capital_plus_energy_floor_usd_per_water_kg')]
        for key, value, metric in cases:
            with self.subTest(control=key):
                self.assertNotEqual(a[metric], ceres_scenario(7000, **{key: value})[metric])
        self.assertEqual(ceres_scenario(7000, uptime=0)['capital_plus_energy_floor_usd_per_water_kg'], None)

    def test_composition_is_reproducible_and_uncertainty_changes_spread(self):
        import numpy as np
        a = correlated_composition_draws({'Ryugu': .075}, family_sigma=0, site_sigma=0)['Ryugu']
        b = correlated_composition_draws({'Ryugu': .075})['Ryugu']
        self.assertAlmostEqual(float(np.std(a)), 0)
        self.assertGreater(float(np.std(b)), 0)
        self.assertTrue(np.array_equal(b, correlated_composition_draws({'Ryugu': .075})['Ryugu']))

    def test_bioleach_anchors_are_not_final_refining_yields(self):
        r = element_recovery(1e6, 100, {'Pt': 1}, .6, {'pgm_process': 'bioleach_iss', 'refining_yield': {'Pt': .5}})
        self.assertAlmostEqual(r['Pt']['saleable_kg'], 100 * .0029 * .5)

    def test_cashflow_hand_calculation(self):
        r = cashflow_diagnostics({'Sales_period_years': 1, 'Total_mission_years': 2,
            'Gross_revenue': 110, 'Discount_rate': .1, 'Total_cost': 50}, options={'terminal_value': 20})
        self.assertAlmostEqual(r['npv_excluding_terminal'], 110 / 1.1**3 - 50)
        self.assertAlmostEqual(r['npv_including_terminal'], 130 / 1.1**3 - 50)
        self.assertEqual(r['first_positive_operating_cashflow_year'], 3)


class IntegratedTests(unittest.TestCase):
    def test_small_input_is_kg_not_tonnes(self):
        self.assertEqual(run_case(params={'Targeted Mined Regolith': 100})['Regolith_mass_kg'], 100)

    def test_water_and_mass_conservation(self):
        r = run_case(water_to_propellant_fraction=.3)
        self.assertAlmostEqual(r['Recoverable_water_kg'], r['Water_for_sale_kg'] + r['Water_to_propellant_kg'])
        self.assertLessEqual(r['Recoverable_water_kg'], r['Contained_water_kg'])
        self.assertAlmostEqual(sum(r['Cost_breakdown'].values()), r['Total_cost'])

    def test_destinations_match_transport(self):
        for architecture, destination in [('earth_raw', 'Earth_Surface'), ('earth_refined', 'Earth_Surface'),
                                           ('cislunar', 'Lunar_Orbit'), ('in_space', 'Deep_Space'), ('none', 'Earth_Surface')]:
            with self.subTest(architecture=architecture):
                r = run_case(return_architecture=architecture, water_destination='Mars_Surface')
                self.assertEqual(r['Water_destination'], destination)
                if destination == 'Earth_Surface':
                    self.assertEqual(r['Water_revenue'], 0)

    def test_main_water_sliders_each_reduce_mass(self):
        base = run_case()
        for key, value in [('Bulk Water Abundance', 3), ('Water Liberation Yield', .3),
                           ('Water Vapor Capture Efficiency', .3), ('Water Processing Uptime', .3)]:
            with self.subTest(control=key):
                self.assertLess(run_case(params={key: value})['Recoverable_water_kg'], base['Recoverable_water_kg'])
        self.assertEqual(run_case(params={'Hydrated Mineral Fraction': 20})['Recoverable_water_kg'], base['Recoverable_water_kg'])

    def test_mining_rate_changes_time_not_fixed_feed_yield(self):
        base = run_case()
        slow = run_case(params={'Mining Rate (kg/day)': 1000})
        self.assertGreater(slow['Total_mission_years'], base['Total_mission_years'])
        self.assertEqual(slow['Recoverable_water_kg'], base['Recoverable_water_kg'])

    def test_stage_qualification_and_cost(self):
        base = run_case()
        r = run_case(research_options={'stage_readiness': {'processing': {'qualification_days': 365.25, 'contingency_cost': 123}}})
        self.assertAlmostEqual(r['Total_mission_years'], base['Total_mission_years'] + 1)
        self.assertAlmostEqual(r['Total_cost'], base['Total_cost'] + 123)

    def test_energy_price_and_microwave_control(self):
        a = run_case(research_options={'water_energy_kwh_kg': 5, 'electricity_usd_kwh': 1})
        b = run_case(research_options={'water_energy_kwh_kg': 10, 'electricity_usd_kwh': 1})
        self.assertAlmostEqual(b['Processing_energy_kwh'], a['Processing_energy_kwh'] * 2)
        self.assertGreater(b['Total_cost'], a['Total_cost'])
        c = run_case(research_options={'water_process': 'microwave_free_ice', 'microwave_collection': .29})
        d = run_case(research_options={'water_process': 'microwave_free_ice', 'microwave_collection': .63})
        self.assertGreater(d['Recoverable_water_kg'], c['Recoverable_water_kg'])

    def test_terminal_value_affects_headline_exactly_once(self):
        a = run_case()
        b = run_case(research_options={'terminal_value': 1e6})
        expected = 1e6 / (1 + a['Discount_rate'])**(a['Total_mission_years'] + a['Sales_period_years'])
        self.assertAlmostEqual(b['NPV_net'] - a['NPV_net'], expected, places=5)
        self.assertEqual(a['Gross_revenue'], b['Gross_revenue'])

    def test_process_risk_changes_risk_npv_only(self):
        a = run_case()
        b = run_case(research_options={'process_success_probability': .5})
        self.assertEqual(a['NPV_net'], b['NPV_net'])
        self.assertLess(b['Risk_adjusted_NPV'], a['Risk_adjusted_NPV'])

    def test_pgm_and_bioleach_branches_run(self):
        for process in ('conventional', 'bioleach_iss'):
            with self.subTest(process=process):
                r = run_case(kind='M', return_architecture='earth_refined', research_options={'pgm_process': process})
                self.assertTrue(r)
                self.assertGreaterEqual(r['Recoverable_PGM_kg'], 0)
                self.assertAlmostEqual(sum(r['Annual_sales_revenue']), r['Gross_revenue'])

    def test_screenshot_bulk_case_fails_power_time_screen(self):
        r = run_case(return_architecture='earth_raw')
        self.assertFalse(r['Electric_power_time_screen']['return_cargo_tug']['power_time_feasible'])
        self.assertGreater(r['Bulk_transport_details']['electric_propellant_mass_kg'], r['Electric_propellant_mass_kg'])

    def test_single_program_npv_matches_terminal_headline(self):
        r = run_case(research_options={'terminal_value': 1e6})
        program = m.compute_multi_mission_economics(r, num_missions=1)
        self.assertAlmostEqual(program['total_npv'], r['NPV_net'])

    def test_net_capture_retention_is_explicit(self):
        r = run_case(capture_method='gravity_tractor', asteroid_diameter_m=50)
        self.assertAlmostEqual(r['Recoverable_water_kg'], 74812.5 * .98)
        self.assertAlmostEqual(r['Water_effective_recovery_fraction'], .7 * .75 * .95 * .98)

    def test_all_propulsion_branches(self):
        for propulsion in m.PROPULSION_ARCHITECTURES:
            with self.subTest(propulsion=propulsion):
                r = run_case(propulsion_architecture=propulsion)
                self.assertTrue(r)
                self.assertTrue(math.isfinite(r['NPV_net']))

    def test_depot_controls_have_conditional_effects(self):
        base = dict(research_options={'refuel_at_asteroid': True},
                    propulsion_architecture='chemical', water_to_propellant_fraction=.3)
        a = run_case(**base)
        for key, value, output in [('propellant_conversion_efficiency', .5, 'Propellant_produced_kg'),
                                  ('daily_boiloff_fraction', .1, 'Propellant_produced_kg'),
                                  ('h2_energy_kwh_kg', 90, 'Total_cost')]:
            opts = {'refuel_at_asteroid': True, 'electricity_usd_kwh': 1,
                    'storage_days': 10, key: value}
            changed = run_case(propulsion_architecture='chemical', water_to_propellant_fraction=.3, research_options=opts)
            reference = run_case(propulsion_architecture='chemical', water_to_propellant_fraction=.3,
                research_options={'refuel_at_asteroid': True, 'electricity_usd_kwh': 1, 'storage_days': 10})
            with self.subTest(control=key):
                self.assertNotEqual(changed[output], reference[output])
        self.assertGreaterEqual(a['Avoided_earth_propellant_supply_cost'], 0)

    def test_logistics_controls_and_terminal_cost(self):
        a = run_case()
        for key in ('loading_efficiency', 'transfer_probability', 'capture_probability'):
            with self.subTest(control=key):
                self.assertLess(run_case(research_options={key: .5})['Recoverable_water_kg'], a['Recoverable_water_kg'])
        for key in ('surface_launch_dv_kms', 'terminal_dv_kms', 'contingency_dv_kms'):
            with self.subTest(control=key):
                self.assertGreater(run_case(research_options={key: .1})['Total_cost'], a['Total_cost'])
        self.assertAlmostEqual(run_case(research_options={'terminal_guidance_cost': 123})['Total_cost'], a['Total_cost'] + 123)

    def test_abandonment_is_separate_alternative(self):
        a = run_case()
        b = run_case(research_options={'prospecting_cost': 100, 'abandonment_salvage': 50, 'abandonment_year': 2})
        self.assertEqual(a['NPV_net'], b['NPV_net'])
        self.assertAlmostEqual(b['Financial_diagnostics']['abandonment_npv'], -100 + 50 / 1.1**2)


if __name__ == '__main__':
    unittest.main()
