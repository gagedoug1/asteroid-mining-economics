"""Headless UI checks with mocked JPL lookup and no OpenAI calls."""
import unittest
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
import asteroid_main_driver as driver
APP_PATH = str(Path(__file__).resolve().parents[1] / 'app.py')


class AppSmokeTests(unittest.TestCase):
    def test_initial_and_advanced_render(self):
        app = AppTest.from_file(APP_PATH, default_timeout=60).run()
        self.assertEqual(len(app.exception), 0)
        app.session_state['temp_asteroid_type'] = 'C'
        app.checkbox[0].check().run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any(s.label == 'Ceres thermal concept Isp (s)' for s in app.selectbox))

    def test_mission_results_render_without_external_api(self):
        app = AppTest.from_file(APP_PATH, default_timeout=60).run()
        app.session_state['temp_asteroid_type'] = 'C'
        app.checkbox[0].check().run()
        app.text_input[0].set_value('162173 Ryugu')
        with patch.object(driver, 'classify_asteroid_sbdb', return_value=('C', 'Cb', .05, 1.19, .191, 5.9)), patch.object(driver, 'client', None):
            next(b for b in app.button if b.label.casefold() == 'run mission analysis').click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any('incompatible' in e.value for e in app.error))

    def test_zero_revenue_page_no_longer_crashes(self):
        app = AppTest.from_file(APP_PATH, default_timeout=60).run()
        app.session_state['temp_asteroid_type'] = 'C'
        app.checkbox[0].check().run()
        next(s for s in app.selectbox if s.label.casefold() == 'return / delivery architecture').select('earth_raw').run()
        with patch.object(driver, 'classify_asteroid_sbdb', return_value=('C', 'Cb', .05, 1.19, .191, 5.9)), patch.object(driver, 'client', None):
            next(b for b in app.button if b.label.casefold() == 'run mission analysis').click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any(item.value == 'Undefined from $0' for item in app.metric))
        self.assertEqual(len(app.json), 0)

    def test_discover_mocked_query_renders_explained_rankings(self):
        candidates = [dict(name=f'Review {kind}', type=kind, distance_AU=1.19,
            eccentricity=.191, inclination=5.9, diameter_km=1.0,
            diameter_quality='Reported diameter', data_quality='Observed spectrum',
            spectral_class=kind, delta_v=10.37) for kind in ('C', 'M', 'S')]
        app = AppTest.from_file(APP_PATH, default_timeout=60).run()
        with patch.object(driver, 'find_profitable_asteroids', return_value=candidates), patch.object(driver, 'client', None):
            app.button(key='search_btn').click().run()
        self.assertEqual(len(app.exception), 0)
        self.assertTrue(any('Scheduled feed (kg)' in item.value for item in app.markdown))


if __name__ == '__main__':
    unittest.main()
