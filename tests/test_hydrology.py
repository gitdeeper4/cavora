"""
Unit tests for hydrology module.
"""

import unittest
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cavora.hydrology.discharge_prediction import DischargePredictor
from cavora.hydrology.groundwater_flow import GroundwaterFlow
from cavora.hydrology.water_chemistry import WaterChemistry
from cavora.hydrology.sump_dynamics import SumpDynamics


class TestDischargePredictor(unittest.TestCase):
    """Test cases for DischargePredictor class."""
    
    def setUp(self):
        self.dp = DischargePredictor()
    
    def test_add_discharge_measurement(self):
        self.dp.add_discharge_measurement(0, 0.15)
        self.assertEqual(len(self.dp.discharge_history), 1)
    
    def test_predict_discharge(self):
        result = self.dp.predict_discharge(48, 24)
        self.assertIn('discharge', result)
        self.assertIn('confidence', result)
    
    def test_detect_flood_risk(self):
        result = self.dp.detect_flood_risk(0.35)
        self.assertIn('current_risk', result)
        self.assertIn('evacuation_needed', result)
    
    def test_forecast_flood_event(self):
        precip = [{'timestamp': 0, 'amount': 25}]
        result = self.dp.forecast_flood_event(precip)
        self.assertEqual(result.risk_level, "LOW")


class TestGroundwaterFlow(unittest.TestCase):
    """Test cases for GroundwaterFlow class."""
    
    def setUp(self):
        self.gw = GroundwaterFlow()
    
    def test_darcy_velocity(self):
        v = self.gw.darcy_velocity(1e-4, 0.01)
        self.assertGreater(v, 0)
    
    def test_darcy_flux(self):
        Q = self.gw.darcy_flux(1e-4, 0.01, 10.0)
        self.assertGreater(Q, 0)
    
    def test_conduit_velocity(self):
        v = self.gw.conduit_velocity(0.5, 5.0)
        self.assertAlmostEqual(v, 0.1)
    
    def test_analyze_flow_regime(self):
        result = self.gw.analyze_flow_regime(0.5, 1.0)
        self.assertIn('turbulence', result)
        self.assertIn('critical_flow', result)


class TestWaterChemistry(unittest.TestCase):
    """Test cases for WaterChemistry class."""
    
    def setUp(self):
        self.wc = WaterChemistry()
    
    def test_add_sample(self):
        self.wc.add_sample(7.2, 85, 11.5, 210, 450, 2024.5, "TEST")
        self.assertEqual(len(self.wc.samples), 1)
    
    def test_calculate_saturation_index(self):
        si = self.wc.calculate_saturation_index(85, 7.2, 11.5)
        self.assertIsInstance(si, float)
    
    def test_calculate_dissolution_rate(self):
        result = self.wc.calculate_dissolution_rate(85, 7.2, 11.5, 0.15, 100)
        self.assertIn('process', result)
        self.assertIn('rate_mm_yr', result)


class TestSumpDynamics(unittest.TestCase):
    """Test cases for SumpDynamics class."""
    
    def setUp(self):
        self.sd = SumpDynamics(passage_height=2.5)
    
    def test_calculate_volume(self):
        vol = self.sd.calculate_volume(1.5)
        self.assertGreater(vol, 0)
    
    def test_siphon_flow_rate(self):
        Q = self.sd.siphon_flow_rate(2.2)
        self.assertGreaterEqual(Q, 0)
    
    def test_simulate_sump_filling(self):
        result = self.sd.simulate_sump_filling(1.5, 0.1, 24)
        self.assertIn('time', result)
        self.assertIn('water_level', result)
    
    def test_predict_sump_formation(self):
        result = self.sd.predict_sump_formation(0.15, 1.8)
        self.assertIn('time_to_sump', result)
        self.assertIn('action', result)


if __name__ == '__main__':
    unittest.main()
