"""
Unit tests for prediction module.
"""

import unittest
import numpy as np
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cavora.prediction.stability_envelope import StabilityEnvelopePredictor
from cavora.prediction.flood_forecasting import FloodForecasting
from cavora.prediction.route_optimization import RouteOptimization
from cavora.prediction.equipment_positioning import EquipmentPositioning


class TestStabilityEnvelopePredictor(unittest.TestCase):
    """Test cases for StabilityEnvelopePredictor class."""
    
    def setUp(self):
        self.sep = StabilityEnvelopePredictor()
    
    def test_predict_envelope(self):
        state = (2.8, 3.2, 0.087)
        envelope = self.sep.predict_envelope(state, 2.0)
        
        self.assertIsNotNone(envelope)
        self.assertGreater(envelope.probability, 0)
        self.assertLess(envelope.probability, 1)
    
    def test_predict_safe_time(self):
        state = (2.8, 3.2, 0.087)
        result = self.sep.predict_safe_time(state)
        
        self.assertIn('safe_time_years', result)
        self.assertIn('safe_time_hours', result)
    
    def test_get_stability_trend(self):
        history = [(2.5, 3.0, 0.08), (2.6, 3.1, 0.082), (2.7, 3.2, 0.084)]
        times = [0, 1, 2]
        
        result = self.sep.get_stability_trend(history, times)
        self.assertIn('trend', result)


class TestFloodForecasting(unittest.TestCase):
    """Test cases for FloodForecasting class."""
    
    def setUp(self):
        self.ff = FloodForecasting()
    
    def test_forecast_from_precipitation(self):
        precip = [
            {'time': 0, 'amount': 25},
            {'time': 6, 'amount': 40}
        ]
        
        forecast = self.ff.forecast_from_precipitation(
            precip,
            current_discharge=0.15,
            current_level=0.45
        )
        
        self.assertIsNotNone(forecast)
        self.assertGreater(forecast.peak_discharge, 0)
        self.assertIn(forecast.severity, ['LOW', 'MODERATE', 'HIGH', 'EXTREME'])
    
    def test_get_evacuation_timing(self):
        precip = [{'time': 0, 'amount': 25}]
        forecast = self.ff.forecast_from_precipitation(precip, 0.15, 0.45)
        
        timing = self.ff.get_evacuation_timing(forecast, exit_time=2.0)
        
        self.assertIn('action', timing)
        self.assertIn('time_available_hours', timing)
    
    def test_calculate_flood_probability(self):
        prob = self.ff.calculate_flood_probability(0.35, 5.0, 0.05)
        self.assertGreaterEqual(prob, 0)
        self.assertLessEqual(prob, 1)


class TestRouteOptimization(unittest.TestCase):
    """Test cases for RouteOptimization class."""
    
    def setUp(self):
        self.ro = RouteOptimization()
        
        # Add test nodes
        self.ro.add_node("A", 0, 0, 0, stability=1.0)
        self.ro.add_node("B", 100, 50, -50, stability=0.9)
        self.ro.add_node("C", 200, 100, -100, stability=0.7)
        
        # Add connections
        self.ro.add_connection("A", "B")
        self.ro.add_connection("B", "C")
        self.ro.add_connection("A", "C")
    
    def test_find_optimal_route(self):
        route = self.ro.find_optimal_route("A", "C", safety_weight=0.5)
        
        self.assertIn('path', route)
        self.assertIn('total_distance', route)
        self.assertGreater(route['total_distance'], 0)
    
    def test_find_safest_route(self):
        route = self.ro.find_safest_route("A", "C", min_stability=0.6)
        
        self.assertIn('path', route)
        self.assertIn('min_stability', route)
        self.assertGreaterEqual(route['min_stability'], 0.6)
    
    def test_calculate_route_risk(self):
        path = ["A", "B", "C"]
        hazard_zones = [{
            'position': (50, 25, -25),
            'radius': 100,
            'risk_level': 0.8
        }]
        
        risk = self.ro.calculate_route_risk(path, hazard_zones)
        
        self.assertIn('assessment', risk)
        self.assertIn('max_risk', risk)


class TestEquipmentPositioning(unittest.TestCase):
    """Test cases for EquipmentPositioning class."""
    
    def setUp(self):
        self.ep = EquipmentPositioning(budget=5000)
        
        # Add passage points
        for i in range(10):
            self.ep.add_passage_point(
                i*50, i*25, -i*20,
                importance=0.5 + i/20
            )
    
    def test_optimize_sensor_placement(self):
        sensors = self.ep.optimize_sensor_placement(n_sensors=3)
        
        self.assertEqual(len(sensors), 3)
        for sensor in sensors:
            self.assertEqual(sensor['equipment_type'], 'sensor')
    
    def test_optimize_emergency_caches(self):
        caches = self.ep.optimize_emergency_caches(n_caches=2)
        
        self.assertEqual(len(caches), 2)
        for cache in caches:
            self.assertEqual(cache['equipment_type'], 'emergency_cache')
    
    def test_calculate_budget_usage(self):
        self.ep.optimize_sensor_placement(n_sensors=3)
        budget = self.ep.calculate_budget_usage()
        
        self.assertIn('total_cost', budget)
        self.assertIn('remaining', budget)
        self.assertIn('over_budget', budget)


if __name__ == '__main__':
    unittest.main()
