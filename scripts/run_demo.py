"""Offline, fixed-input arithmetic example; not a historical mission reproduction."""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pandas as pd
from asteroid_main_driver import compute_economics_enhanced


def run_demo():
    inputs = {
        'Targeted Mined Regolith': 2_000_000,
        'Mining Rate (kg/day)': 2000,
        'Discount Rate (real)': .10,
        'Sales Period (years)': 5,
        'Bulk Water Abundance': 7.5,
        'Water Liberation Yield': .70,
        'Water Vapor Capture Efficiency': .75,
        'Water Processing Uptime': .95,
    }
    frame = pd.DataFrame({'Parameter': list(inputs), 'Value': list(inputs.values())})
    result = compute_economics_enhanced(frame, 'Fixed Ryugu-inspired scenario', 'C',
        1.19, .191, 5.9, cost_scenario='current',
        propulsion_architecture='solar_electric', return_architecture='cislunar',
        capture_method='standard', water_destination='Lunar_Orbit', research_options={})
    if not result:
        raise RuntimeError('Offline example failed; inspect the printed calculation error')
    expected_water = 2_000_000 * .075 * .70 * .75 * .95
    assert math.isclose(result['Recoverable_water_kg'], expected_water, rel_tol=1e-12)
    assert math.isclose(result['Total_cost'], sum(result['Cost_breakdown'].values()), rel_tol=1e-12)
    return {
        'basis': 'Fixed assumed inputs; no live JPL/OpenAI calls; not Hayabusa2',
        'inputs': inputs,
        'architecture': {'propulsion': 'solar_electric', 'return': 'cislunar', 'capture': 'standard'},
        'recovered_water_kg': result['Recoverable_water_kg'],
        'contained_water_kg': result['Contained_water_kg'],
        'mission_years': result['Total_mission_years'],
        'total_cost_usd': result['Total_cost'],
        'gross_sales_usd': result['Gross_revenue'],
        'npv_usd': result['NPV_net'],
        'risk_adjusted_npv_usd': result['Risk_adjusted_NPV'],
        'power_time_checks': result['Electric_power_time_screen'],
        'interpretation': 'Conditional scenario arithmetic. Failed power/time checks reject that combination, even if financial values appear favorable.',
    }


if __name__ == '__main__':
    print(json.dumps(run_demo(), indent=2, allow_nan=False))
