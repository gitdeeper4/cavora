"""
Unit tests for Van der Pol oscillator models.

Author: Samir Baladi
"""

import unittest
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cavora.core.van_der_pol import VanDerPolOscillator, CoupledVLFOscillator


class TestVanDerPolOscillator(unittest.TestCase):
    """Test cases for VanDerPolOscillator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.osc = VanDerPolOscillator(mu=0.15, omega0=0.05)
    
    def test_initialization(self):
        """Test oscillator initialization."""
        self.assertEqual(self.osc.mu, 0.15)
        self.assertEqual(self.osc.omega0, 0.05)
        self.assertAlmostEqual(self.osc.omega0_sq, 0.0025)
    
    def test_limit_cycle_amplitude(self):
        """Test limit cycle amplitude calculation."""
        amplitude = self.osc.get_limit_cycle_amplitude()
        expected = 2 * np.sqrt(0.15 / 0.0025)
        self.assertAlmostEqual(amplitude, expected)
    
    def test_limit_cycle_period(self):
        """Test limit cycle period calculation."""
        period = self.osc.get_limit_cycle_period()
        expected = 2 * np.pi / 0.05
        self.assertAlmostEqual(period, expected)
    
    def test_system_equations(self):
        """Test system equations."""
        t = 0
        y = np.array([2.0, 0.1])
        F_ext = 0.0
        
        deriv = self.osc.system_equations(t, y, F_ext)
        
        self.assertEqual(len(deriv), 2)
        self.assertIsInstance(deriv[0], float)
        self.assertIsInstance(deriv[1], float)
    
    def test_simulation(self):
        """Test simulation."""
        t_span = (0, 10)
        y0 = (0.5, 0.0)
        
        result = self.osc.simulate(t_span, y0)
        
        self.assertIn('t', result)
        self.assertIn('V', result)
        self.assertIn('V_dot', result)
        self.assertTrue(len(result['t']) > 0)
        self.assertEqual(len(result['t']), len(result['V']))


class TestCoupledVLFOscillator(unittest.TestCase):
    """Test cases for CoupledVLFOscillator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.osc = CoupledVLFOscillator()
    
    def test_initialization(self):
        """Test oscillator initialization."""
        self.assertEqual(self.osc.mu_v, 0.15)
        self.assertEqual(self.osc.mu_l, 0.10)
        self.assertEqual(self.osc.mu_f, 0.05)
        self.assertEqual(self.osc.k_vf, 0.23)
        self.assertEqual(self.osc.k_lf, -0.18)
        self.assertEqual(self.osc.k_fv, 0.31)
        self.assertEqual(self.osc.k_fl, -0.25)
    
    def test_system_equations(self):
        """Test system equations."""
        t = 0
        y = np.array([2.5, 3.0, 0.08])
        
        deriv = self.osc.system_equations(t, y)
        
        self.assertEqual(len(deriv), 3)
        self.assertIsInstance(deriv[0], float)
        self.assertIsInstance(deriv[1], float)
        self.assertIsInstance(deriv[2], float)
    
    def test_simulation(self):
        """Test simulation."""
        t_span = (0, 10)
        y0 = (2.5, 3.0, 0.08)
        
        result = self.osc.simulate(t_span, y0)
        
        self.assertIn('t', result)
        self.assertIn('V', result)
        self.assertIn('L', result)
        self.assertIn('F', result)
        self.assertTrue(len(result['t']) > 0)
        self.assertEqual(len(result['t']), len(result['V']))
        self.assertEqual(len(result['t']), len(result['L']))
        self.assertEqual(len(result['t']), len(result['F']))
    
    def test_stability_envelope(self):
        """Test stability envelope calculation."""
        # Stable state
        state = (2.5, 3.0, 0.08)
        envelope = self.osc.get_stability_envelope(state)
        
        self.assertIn('score', envelope)
        self.assertIn('level', envelope)
        self.assertIn('alert', envelope)
        self.assertIn('color', envelope)
        self.assertIn('action', envelope)
        self.assertIn('max_hours', envelope)
        
        self.assertGreaterEqual(envelope['score'], 80)  # Should be stable
        
        # Unstable state
        state = (5.0, 8.0, 0.5)
        envelope = self.osc.get_stability_envelope(state)
        
        self.assertLess(envelope['score'], 60)  # Should be unstable
    
    def test_coupling_interpretation(self):
        """Test coupling interpretation."""
        interpretation = self.osc.get_coupling_interpretation()
        
        self.assertIn('k_vf', interpretation)
        self.assertIn('k_lf', interpretation)
        self.assertIn('k_fv', interpretation)
        self.assertIn('k_fl', interpretation)
        self.assertIsInstance(interpretation['k_vf'], str)


if __name__ == '__main__':
    unittest.main()
