"""Destination, cargo, cash flow and summary regressions. No network or paid API calls."""
from pathlib import Path
from unittest import TestCase
from unittest.mock import Mock, patch

import pandas as pd
from streamlit.testing.v1 import AppTest
import asteroid_main_driver as model


def mission(kind, market, route=None, **kwargs):
    frame = pd.DataFrame({
        'Parameter': ['Targeted Mined Regolith', 'Sales Period (years)', 'PGM Grade (Pt+Ir+Rh)'],
        'Value': [2_000_000, 5, 110],
    })
    return model.compute_economics_enhanced(
        frame, 'Offline example', kind, 1.19, 0.191, 5.9,
        propulsion_architecture='solar_electric', target_market=market,
        return_architecture=route, **kwargs)


class MarketTests(TestCase):
    def test_water_delivery_and_price(self):
        expected = dict(Earth_Surface=0, LEO=3200, GEO=4200, Lunar_Orbit=6000,
                        Lunar_Surface=50000, Mars_Transfer=17500, Mars_Surface=16000, Deep_Space=45000)
        self.assertEqual(set(expected), set(model.MARKET_ROUTES))
        for market, price in expected.items():
            with self.subTest(market=market):
                result = mission('C', market)
                self.assertEqual(result['Water_destination'], market)
                self.assertAlmostEqual(result['Water_price_per_kg'], price)
                self.assertAlmostEqual(result['Gross_revenue'], result['Water_for_sale_kg'] * price)
                self.assertEqual(result['Speculative_market'], market in model.ROUTE_LIMITS)
                self.assertAlmostEqual(result['Total_cost'], sum(result['Cost_breakdown'].values()))
                self.assertAlmostEqual(result['Return_delta_v_kms'],
                                       result['Bulk_transport_details']['effective_return_delta_v_km_s'])

    def test_earth_metal_sales_require_delivery(self):
        for route in ('earth_raw', 'earth_refined'):
            result = mission('X', 'Earth_Surface', route)
            self.assertGreater(result['PGM_revenue'], 0)
            self.assertAlmostEqual(result['PGM_revenue'], sum(result['Annual_sales_revenue']))
        for kind in ('M', 'S', 'C'):
            self.assertEqual(mission(kind, 'Earth_Surface', 'none')['Gross_revenue'], 0)

    def test_incompatible_routes(self):
        for market, routes in model.MARKET_ROUTES.items():
            for route in model.RETURN_ARCHITECTURES:
                if route in routes:
                    self.assertEqual(model.resolve_delivery(market, route), (market, route))
                else:
                    with self.assertRaises(ValueError):
                        model.resolve_delivery(market, route)

    def test_off_earth_metals_require_local_demand(self):
        for market in set(model.MARKET_ROUTES) - {'Earth_Surface'}:
            with self.subTest(market=market):
                result = mission('M', market)
                self.assertGreater(result['Recoverable_PGM_kg'], 0)
                self.assertEqual(result['PGM_revenue'], 0)
                self.assertTrue(result['Speculative_market'])
                self.assertEqual(result['NPV_net'], -result['Total_cost'])
                self.assertIn('buyer', model.mission_assessment(result))
                offered = mission('M', market, research_options={'pgm_buyer_price_kg': 1234})
                self.assertEqual(offered['Gross_revenue'], 0)

    def test_contract_cap_and_cash_flows(self):
        result = mission('S', 'Mars_Surface', research_options={
            'pgm_buyer_price_kg': 3500, 'pgm_buyer_kg_year': 2})
        self.assertEqual(result['PGM_sold_kg'], 10)
        self.assertEqual(result['Annual_sales_revenue'], [7000] * 5)
        self.assertAlmostEqual(sum(result[m + '_revenue'] for m in model.PGM_RATIOS), 35000)
        self.assertAlmostEqual(result['Discounted_revenue'] - result['Total_cost'], result['NPV_net'])
        self.assertIn('unsold', model.mission_assessment(result))
        unlimited = mission('M', 'Deep_Space', research_options={
            'pgm_buyer_price_kg': 10, 'pgm_buyer_kg_year': 1000})
        self.assertAlmostEqual(unlimited['Gross_revenue'], unlimited['Recoverable_PGM_kg'] * 10)

    def test_cargo_and_duration(self):
        on_site = mission('C', 'Deep_Space')
        self.assertEqual(on_site['Return_transfer_years'], 0)
        self.assertEqual(on_site['Return_transport_propellant_kg'], 0)
        base = mission('C', 'Mars_Surface')
        self.assertNotEqual(base['Return_transfer_years'], mission('C', 'LEO')['Return_transfer_years'])
        extra = mission('C', 'Mars_Surface', research_options={
            'final_leg_cost': 135000, 'final_leg_dv_kms': 1, 'final_leg_days': 12})
        self.assertAlmostEqual(extra['Return_delta_v_kms'] - base['Return_delta_v_kms'], 1)
        self.assertGreater(extra['Return_transport_propellant_kg'], base['Return_transport_propellant_kg'])
        self.assertAlmostEqual(extra['Total_mission_years'] - base['Total_mission_years'], 12/365.25)
        self.assertLess(extra['NPV_net'], base['NPV_net'])
        fee = mission('C', 'Mars_Surface', research_options={'final_leg_cost': 135000})
        self.assertAlmostEqual(fee['Total_cost'] - base['Total_cost'], 135000)
        self.assertAlmostEqual(fee['Return_transport_cost'] - base['Return_transport_cost'], 135000)

    def test_lunar_case_and_water_allocated_to_fuel(self):
        low = mission('C', 'Lunar_Surface', lunar_water_price_case='low',
                      water_to_propellant_fraction=.25)
        high = mission('C', 'Lunar_Surface', lunar_water_price_case='high',
                       water_to_propellant_fraction=.25)
        self.assertAlmostEqual(low['Gross_revenue'], 25000 * low['Water_for_sale_kg'])
        self.assertLess(low['Water_for_sale_kg'], low['Recoverable_water_kg'])
        self.assertAlmostEqual(high['Gross_revenue'], low['Gross_revenue'] * 4)

    def test_price_multiplier_does_not_change_volume_or_cost(self):
        a = mission('C', 'GEO')
        b = mission('C', 'GEO', research_options={'water_price_multiplier': 1.5})
        self.assertEqual(a['Water_for_sale_kg'], b['Water_for_sale_kg'])
        self.assertEqual(a['Total_cost'], b['Total_cost'])
        self.assertAlmostEqual(b['Gross_revenue'], 1.5 * a['Gross_revenue'])
        self.assertAlmostEqual(b['Discounted_revenue'], 1.5 * a['Discounted_revenue'], places=5)

    def test_assessment_reports_constraints_and_terminal_value(self):
        loss = model.mission_assessment(mission('M', 'Earth_Surface'))
        self.assertIn('falls short', loss)
        self.assertIn('largest cost', loss)
        gain = mission('C', 'Lunar_Surface', research_options={'terminal_value': 1e11})
        self.assertGreater(gain['NPV_net'], 0)
        text = model.mission_assessment(gain)
        self.assertIn('exceeds break-even', text)
        self.assertIn('terminal value', text)
        self.assertIn('Speculative', text)
        self.assertIn('power', text)


class AppMarketTests(TestCase):
    def setUp(self):
        self.api = Mock()
        self.enterContext(patch.object(model, 'client', self.api))
        self.lookup = self.enterContext(patch.object(model, 'classify_asteroid_sbdb',
                                        return_value=('M', 'X', .12, .97, .28, 23.4)))
        path = Path(__file__).resolve().parents[1] / 'app.py'
        self.app = AppTest.from_file(str(path), default_timeout=45).run()

    def run_mission(self):
        next(b for b in self.app.button if b.label.casefold() == 'run mission analysis').click().run()
        self.assertFalse(self.app.exception)
        return self.app.session_state['analysis_results']

    def test_no_key_and_contract_inputs(self):
        with patch.object(model, 'client', None):
            app = self.app
            self.assertEqual(len(app.selectbox(key='target_market').options), 8)
            app.selectbox(key='target_market').select('Deep_Space').run()
            self.assertEqual(app.selectbox(key='route_Deep_Space').value, 'in_space')
            result = self.run_mission()
            self.assertEqual(result['Gross_revenue'], 0)
            self.assertTrue(any('Mission assessment' in el.value for el in app.markdown))
            self.assertFalse(any('AI summary unavailable' in el.value for el in app.markdown))
            self.assertFalse(any(b.key == 'generate_mission_ai' for b in app.button))
            self.assertFalse(any(el.key == 'metal_timeline' for el in app.selectbox))
            app.number_input(key='Deep_Space_pgm_buyer_price_kg').set_value(1000.0)
            app.number_input(key='Deep_Space_pgm_buyer_kg_year').set_value(1.0).run()
            self.assertNotIn('analysis_results', app.session_state)
            self.assertEqual(self.run_mission()['Gross_revenue'], 5000)
            app.selectbox(key='target_market').select('Mars_Surface').run()
            self.assertEqual(self.run_mission()['Gross_revenue'], 0)
            self.api.chat.completions.create.assert_not_called()

    def test_ai_only_on_click_then_expires(self):
        app = self.app
        call = self.api.chat.completions.create
        call.return_value.choices = [Mock(message=Mock(content='Test output <b>example</b>'))]
        self.run_mission()
        call.assert_not_called()
        app.button(key='generate_mission_ai').click().run()
        call.assert_called_once()
        self.assertTrue(any('Test output &lt;b&gt;' in el.value for el in app.markdown))
        app.run()
        call.assert_called_once()
        self.run_mission()
        self.assertNotIn('mission_ai_text', app.session_state)
        call.side_effect = RuntimeError('private provider detail')
        app.button(key='generate_mission_ai').click().run()
        self.assertFalse(app.exception)
        self.assertTrue(any('could not be generated' in e.value for e in app.warning))
        self.assertFalse(any('private provider detail' in e.value for e in app.warning))
        self.assertTrue(any('Mission assessment' in e.value for e in app.markdown))

    def test_switch_to_water_and_choose_route(self):
        self.lookup.return_value = ('C', 'Cb', .05, 1.19, .191, 5.9)
        app = self.app
        app.text_input(key='main_asteroid_input').set_value('162173 Ryugu').run()
        self.assertEqual(app.selectbox(key='target_market').value, 'Lunar_Orbit')
        app.selectbox(key='target_market').select('Mars_Surface').run()
        app.number_input(key='Mars_Surface_final_leg_cost').set_value(5e6).run()
        result = self.run_mission()
        self.assertEqual(result['Water_destination'], 'Mars_Surface')
        self.assertEqual(result['Cost_breakdown']['Final_delivery_leg'], 5e6)
        self.assertTrue(any('Speculative' in e.value for e in app.warning))
        app.selectbox(key='target_market').select('Earth_Surface').run()
        self.assertNotIn('analysis_results', app.session_state)
        self.assertNotIn('mission_ai_text', app.session_state)
