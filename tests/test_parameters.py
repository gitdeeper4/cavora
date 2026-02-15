"""
Unit tests for parameters module.
"""

import unittest
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cavora.parameters.vertical_passage import VerticalPassage
from cavora.parameters.lateral_conduit import LateralConduit
from cavora.parameters.flowstone_deposition import FlowstoneDeposition
from cavora.parameters.coupling_dynamics import CouplingDynamics


class TestVerticalPassage(unittest.TestCase):
    """Test cases for VerticalPassage class."""
    
    def setUp(self):
        self.vp = VerticalPassage(alpha0=2.5)
    
    def test_add_measurement(self):
        self.vp.add_measurement(2.8, 5.0, 2024.5, "TEST-001")
        self.assertEqual(len(self.vp.measurements), 1)
        self.assertEqual(self.vp.measurements[0].station_id, "TEST-001")
    
    def test_calculate_structural_integrity(self):
        self.vp.add_measurement(2.8, 5.0, 2024.5, "TEST-001")
        result = self.vp.calculate_structural_integrity()
        self.assertIn('score', result)
        self.assertIn('assessment', result)
        self.assertGreater(result['score'], 0)
    
    def test_predict_ceiling_stability(self):
        result = self.vp.predict_ceiling_stability(span=3.5)
        self.assertIn('status', result)
        self.assertIn('safety_factor', result)


class TestLateralConduit(unittest.TestCase):
    """Test cases for LateralConduit class."""
    
    def setUp(self):
        self.lc = LateralConduit(beta0=3.0)
    
    def test_add_measurement(self):
        self.lc.add_measurement(3.2, 0.15, 0.45, 2024.5, "TEST-001")
        self.assertEqual(len(self.lc.measurements), 1)
        self.assertEqual(self.lc.measurements[0].station_id, "TEST-001")
    
    def test_calculate_hydrological_response(self):
        result = self.lc.calculate_hydrological_response(0.5, 0.2)
        expected = 0.15 * 0.5 + 0.25 * 0.2
        self.assertAlmostEqual(result, expected)
    
    def test_predict_width_from_hydrology(self):
        self.lc.add_measurement(3.2, 0.15, 0.45, 2024.5, "TEST-001")
        result = self.lc.predict_width_from_hydrology(0.35, 0.85)
        self.assertIn('predicted_width', result)


class TestFlowstoneDeposition(unittest.TestCase):
    """Test cases for FlowstoneDeposition class."""
    
    def setUp(self):
        self.fd = FlowstoneDeposition(F0=0.5)
    
    def test_add_measurement(self):
        self.fd.add_measurement(2.5, 0.087, 15, 2024.5, "TEST-001")
        self.assertEqual(len(self.fd.measurements), 1)
    
    def test_calculate_thickness(self):
        t = np.linspace(0, 100, 10)
        result = self.fd.calculate_thickness(t)
        self.assertEqual(len(result), len(t))
    
    def test_analyze_deposition_rate(self):
        self.fd.add_measurement(2.5, 0.087, 15, 2020.5, "TEST-001")
        self.fd.add_measurement(3.2, 0.085, 18, 2024.5, "TEST-001")
        result = self.fd.analyze_deposition_rate()
        self.assertIn('mean_rate', result)


class TestCouplingDynamics(unittest.TestCase):
    """Test cases for CouplingDynamics class."""
    
    def setUp(self):
        self.cd = CouplingDynamics()
    
    def test_add_state(self):
        self.cd.add_state(2024.5, 2.5, 3.0, 0.08)
        self.assertEqual(len(self.cd.V_history), 1)
    
    def test_compute_derivatives(self):
        result = self.cd.compute_derivatives(2.5, 3.0, 0.08)
        self.assertIn('dVdt', result)
        self.assertIn('dLdt', result)
        self.assertIn('dFdt', result)
    
    def test_get_physical_interpretation(self):
        result = self.cd.get_physical_interpretation()
        self.assertIn('k_vf', result)
        self.assertIn('k_lf', result)
        self.assertIn('k_fv', result)
        self.assertIn('k_fl', result)


if __name__ == '__main__':
    unittest.main()
