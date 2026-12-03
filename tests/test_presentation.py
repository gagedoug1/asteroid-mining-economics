"""Display regressions: no mathematical/model mutations."""
import math
import unittest
from unittest.mock import patch
import pandas as pd
import presentation as p
import asteroid_main_driver as driver
from test_audit import run_case


class PresentationTests(unittest.TestCase):
    def test_currency_is_escaped_in_markdown(self):
        with patch.object(p._st, 'markdown') as output:
            p.ui.markdown('Launch: $1,234\nFuel: $567')
            self.assertEqual(output.call_args.args[0], 'Launch: \\$1,234\nFuel: \\$567')

    def test_css_and_explicit_html_are_untouched(self):
        html = '<div>$123</div>'
        with patch.object(p._st, 'markdown') as output:
            p.ui.markdown(html, unsafe_allow_html=True)
            self.assertEqual(output.call_args.args[0], html)

    def test_full_notes_and_escape_are_retained(self):
        notes = 'A complete explanation that exceeds fifty characters and must remain visible. <script>bad()</script>'
        frame = pd.DataFrame([{'Method': 'Net capture', 'Notes': notes}])
        original = frame.copy(deep=True)
        with patch.object(p._st, 'markdown') as output:
            p.display_table(frame, hide_index=True)
            markup = output.call_args.args[0]
        self.assertIn('must remain visible.', markup)
        self.assertIn('&lt;script&gt;', markup)
        self.assertNotIn('<script>', markup)
        pd.testing.assert_frame_equal(frame, original)

    def test_full_metric_number_and_negative_currency(self):
        with patch.object(p._st, 'metric') as output:
            p.display_metric('NET PRESENT VALUE', '$-1,554,123,456')
        self.assertEqual(output.call_args.args, ('Net present value', '-$1,554,123,456'))

    def test_metric_delta_color_and_help_are_native(self):
        with patch.object(p._st, 'metric') as output:
            p.display_metric('NPV', '$123', delta='10%', delta_color='inverse', help='Description')
        self.assertEqual(output.call_args.kwargs['delta'], '10%')
        self.assertEqual(output.call_args.kwargs['delta_color'], 'inverse')
        self.assertEqual(output.call_args.kwargs['help'], 'Description')

    def test_indented_markdown_stays_prose_and_separate_list_items(self):
        source = '''
            **Heading**

            - First item
            - Second item

            **Next section**
            A sentence with $100 and $200.
            '''
        with patch.object(p._st, 'markdown') as output:
            p.ui.markdown(source)
        text = output.call_args.args[0]
        self.assertIn('\n- First item\n- Second item', text)
        self.assertIn('\n**Next section**', text)
        self.assertNotIn('\n    ', text)
        self.assertIn('\\$100 and \\$200', text)

    def test_caption_currency_is_not_latex(self):
        with patch.object(p._st, 'caption') as output:
            p.ui.caption('NPV: $0 minus $100 = $-100')
        self.assertEqual(output.call_args.args[0], 'NPV: \\$0 minus \\$100 = \\$-100')

    def test_wide_comparison_uses_cards(self):
        frame = pd.DataFrame([{f'Field {i}': 'Unabridged description' for i in range(10)}])
        with patch.object(p._st, 'markdown') as output:
            p.display_table(frame, hide_index=True)
            markup = output.call_args.args[0]
        self.assertIn('result-record', markup)
        self.assertEqual(markup.count('class="result-field"'), 9)

    def test_no_emoji_or_phase_labels(self):
        self.assertEqual(p.clean_text('### 🛢️ PROPELLANT DEPOT ANALYSIS (Phase 3.3)'), '### Propellant depot analysis')

    def test_financial_cell_formatting(self):
        self.assertEqual(p._cell(-1550705967.4662, 'NPV'), '-$1,550,705,967')
        self.assertEqual(p._cell(.12, 'Discount rate'), '12%')
        self.assertEqual(p._cell(-1594356382.0059, 'Cumulative present value'), '-$1,594,356,382')


class BreakEvenRegressionTests(unittest.TestCase):
    def test_zero_water_revenue_has_absolute_target_not_a_percentage(self):
        result = run_case(return_architecture='earth_raw')
        self.assertEqual(result['Gross_revenue'], 0)
        data = driver.analyze_breakeven(result, return_data=True)
        revenue = data['scenarios']['revenue_increase']
        self.assertFalse(revenue['relative_increase_defined'])
        self.assertTrue(math.isfinite(revenue['target_revenue']))
        self.assertTrue(math.isinf(revenue['increase_needed_pct']))

    def test_zero_metal_output_does_not_divide_by_zero(self):
        result = run_case(kind='M', return_architecture='earth_refined',
            research_options={'stage_capacities_kg_day': {'processing': 0}})
        self.assertEqual(result['Gross_revenue'], 0)
        data = driver.analyze_breakeven(result, return_data=True)
        self.assertFalse(data['scenarios']['revenue_increase']['relative_increase_defined'])

    def test_zero_launch_mass_is_handled(self):
        result = run_case(return_architecture='earth_raw')
        result['Total_launch_mass_kg'] = 0
        data = driver.analyze_breakeven(result, return_data=True)
        self.assertEqual(data['scenarios']['cost_reduction']['current_launch_cost_per_kg'], 0)


if __name__ == '__main__':
    unittest.main()
