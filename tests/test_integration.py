"""
Integration tests for CAVORA modules.
Tests the complete workflow from data to prediction.
"""

import unittest
import numpy as np
import sys
import os
import tempfile
import json

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from cavora.core import VanDerPolOscillator, CoupledVLFOscillator
from cavora.parameters import VerticalPassage, LateralConduit, FlowstoneDeposition
from cavora.parameters import CouplingDynamics
from cavora.cdz import CDZDetector, CDZClassifier, CDZRiskAssessment
from cavora.prediction import StabilityEnvelopePredictor, FloodForecasting
from cavora.survey import CompassParser, StationAnalysis
from cavora.monitoring import CPDLInterface


class TestIntegrationWorkflow(unittest.TestCase):
    """Complete workflow integration test."""
    
    def setUp(self):
        """Set up test data."""
        # Sample survey data
        self.survey_data = """# TEST CAVE - Survey
STA1 STA2 15.5 45.0 5.0 2.0 3.0 4.0 2.0
STA2 STA3 22.3 90.0 -2.0 3.0 4.0 5.0 3.0
STA3 STA1 35.2 225.0 -3.0 4.0 5.0 6.0 4.0
"""
        
        # Create temp file
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.dat', delete=False)
        self.temp_file.write(self.survey_data)
        self.temp_file.close()
    
    def tearDown(self):
        """Clean up temp files."""
        os.unlink(self.temp_file.name)
    
    def test_complete_workflow(self):
        """Test complete workflow from survey to prediction."""
        
        # Step 1: Load survey data
        parser = CompassParser()
        survey = parser.parse_file(self.temp_file.name)
        
        self.assertGreater(survey['n_stations'], 0)
        self.assertGreater(survey['n_shots'], 0)
        
        # Step 2: Analyze stations
        sa = StationAnalysis()
        for station in survey['stations']:
            sa.add_station(
                station['name'],
                station['x'],
                station['y'],
                station['z']
            )
        
        for shot in survey['shots']:
            sa.add_connection(
                shot['from'],
                shot['to'],
                shot['length']
            )
        
        network = sa.analyze_network()
        self.assertGreater(network['n_stations'], 0)
        
        # Step 3: Extract VLF parameters
        vp = VerticalPassage()
        lc = LateralConduit()
        fd = FlowstoneDeposition()
        
        # Simulate measurements
        vp.add_measurement(2.8, 5.0, 2024.5, "STA2")
        lc.add_measurement(3.2, 0.15, 0.45, 2024.5, "STA2")
        fd.add_measurement(0.087, 0.087, 12, 2024.5, "STA2")
        
        # Step 4: Analyze coupling
        cd = CouplingDynamics()
        cd.add_state(2024.5, 2.8, 3.2, 0.087)
        
        derivatives = cd.compute_derivatives(2.8, 3.2, 0.087)
        self.assertIn('dVdt', derivatives)
        
        # Step 5: Check for CDZs
        detector = CDZDetector()
        
        # Generate time series
        t = np.linspace(0, 5, 100)
        V = 2.5 + 0.3 * np.sin(t) + 0.05 * np.random.randn(100)
        
        cdzs = detector.detect_from_trajectory(t, V, location="TEST")
        
        # Step 6: Classify CDZ if found
        if cdzs:
            classifier = CDZClassifier()
            metadata = {
                'peak_divergence': 2.3,
                'duration_months': 3.5,
                'co2_flux': 650,
                'depth': 85,
                'water_distance': 3,
                'fracture_density': 2.8
            }
            classification = classifier.get_complete_classification(
                V, V*1.1, V*0.03, t, metadata
            )
            self.assertIn('overall_hazard', classification)
        
        # Step 7: Assess risk
        ra = CDZRiskAssessment()
        risk = ra.assess_risk(
            cdz_proximity=0.3,
            morphological_rate=0.15,
            co2_level=1200,
            water_level_rise=0.05,
            team_size=3,
            time_in_cave=4.0
        )
        
        self.assertIn('total_risk_score', risk)
        self.assertIn('risk_level', risk)
        
        # Step 8: Predict stability
        sep = StabilityEnvelopePredictor()
        state = (2.8, 3.2, 0.087)
        envelope = sep.predict_envelope(state, 1.0)
        
        self.assertGreater(envelope.probability, 0)
        
        # Step 9: Check flood risk
        ff = FloodForecasting()
        flood_risk = ff.detect_flood_risk(0.15)
        
        self.assertIn('current_risk', flood_risk)
        
        print("\n✅ Integration test passed successfully!")
        print(f"  Survey: {survey['n_stations']} stations")
        print(f"  Stability: {envelope.probability:.1%}")
        print(f"  Flood Risk: {flood_risk['current_risk']}")
        print(f"  CDZ Risk: {risk['risk_level']}")


if __name__ == '__main__':
    unittest.main()
