#!/usr/bin/env python3
"""
CAVORA - Enhanced Version with Threshold Logic and Max Risk Dominance
Based on operational recommendations from 2026-02-14 analysis
"""

import numpy as np
from datetime import datetime
import json
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any

class RiskAssessmentEngine:
    """Advanced risk assessment engine with threshold logic and dynamic weights"""
    
    def __init__(self):
        # Dynamic weights based on operational data
        self.weights = {
            'CDZ': 0.35,      # Primary phase transition indicator
            'Q': 0.25,        # Immediate flood risk
            'CO2': 0.20,      # Immediate toxicity risk
            'geometry': 0.12, # Structural risk (slower)
            'F': 0.08         # Accumulative indicator
        }
        
        # Automatic threshold logic
        self.thresholds = {
            'CRITICAL': {'CDZ': 0.75, 'Q': 5.0, 'CO2': 5000},
            'HIGH_RISK': {'CDZ': 0.60, 'Q': 2.0, 'CO2': 2000},
            'UNSTABLE': {'CDZ': 0.50, 'Q': 1.5, 'CO2': 1500},
            'CAUTION': {'CDZ': 0.30, 'Q': 1.0, 'CO2': 1200}
        }
    
    def calculate_max_risk_dominance(self, passages: List[Dict]) -> Dict:
        """
        Calculate Max Risk Dominance Index (MRDI)
        Replaces simple average with weighted critical score
        """
        if not passages:
            return {'mrdi': 0, 'dominant_passage': None, 'raw_scores': []}
        
        # Get stability scores (lower score = higher risk)
        risk_scores = [p.get('stability', 100) for p in passages]
        
        # Find maximum risk (lowest stability score)
        min_score = min(risk_scores)
        max_risk_index = risk_scores.index(min_score)
        dominant_passage = passages[max_risk_index]
        
        # Apply critical weight if risk > 60% (stability < 40)
        if min_score < 40:  # If stability < 40 (risk > 60%)
            mrdi = min_score * 1.5  # 50% penalty
        else:
            mrdi = min_score
        
        # Also calculate worst-passage weighted score
        weights = [0.6, 0.3, 0.1]  # Weights for worst, middle, best
        sorted_scores = sorted(risk_scores)
        wpws = sum(w * s for w, s in zip(weights, sorted_scores[:3]))
        
        return {
            'mrdi': round(min(100, mrdi), 1),
            'wpws': round(wpws, 1),
            'simple_average': round(sum(risk_scores)/len(risk_scores), 1),
            'dominant_passage': dominant_passage.get('name', 'Unknown'),
            'dominant_risk': min_score,
            'all_scores': risk_scores
        }
    
    def apply_threshold_logic(self, passage: Dict) -> Dict:
        """Apply automatic threshold logic for risk classification"""
        cdz = passage.get('cdz', 0)
        q = passage.get('Q', 0)
        co2 = passage.get('CO2', 400)
        name = passage.get('name', 'Unknown')
        
        # Check for automatic HIGH_RISK condition (GOLDEN RULE)
        if cdz >= 0.60 and (q >= 2.0 or co2 >= 1800):
            return {
                'name': name,
                'auto_classification': 'HIGH_RISK',
                'color': '🔴',
                'reason': f'CDZ={cdz:.0%} + Q={q:.1f}/CO2={co2}',
                'action': 'Prepare evacuation immediately',
                'priority': 'IMMEDIATE'
            }
        
        # Check for automatic UNSTABLE condition
        if cdz >= 0.50 and (q >= 1.5 or co2 >= 1500):
            return {
                'name': name,
                'auto_classification': 'UNSTABLE',
                'color': '🟠',
                'reason': f'CDZ={cdz:.0%} approaching threshold',
                'action': 'Activate CDZ protocol',
                'priority': 'HIGH'
            }
        
        # Check for automatic CAUTION condition
        if cdz >= 0.30 and (q >= 1.0 or co2 >= 1200):
            return {
                'name': name,
                'auto_classification': 'CAUTION',
                'color': '🟡',
                'reason': f'CDZ={cdz:.0%} with elevated Q/CO2',
                'action': 'Enhanced monitoring',
                'priority': 'MEDIUM'
            }
        
        return {
            'name': name,
            'auto_classification': 'STABLE',
            'color': '🟢',
            'reason': 'All indicators normal',
            'action': 'Normal survey',
            'priority': 'LOW'
        }
    
    def calculate_risk_score(self, V: float, L: float, F: float, 
                            Q: float, CO2: float, CDZ: float) -> Dict:
        """Calculate comprehensive risk score with new weights"""
        
        # Normalize values
        v_dev = abs(V - 2.5) / 2.5 * 100
        l_dev = abs(L - 3.0) / 3.0 * 100
        f_dev = abs(F - 0.087) / 0.087 * 100
        
        # Geometry score
        geometry_score = (v_dev + l_dev) / 2
        
        # Component scores (0-100, higher = worse)
        scores = {
            'CDZ': CDZ * 100,
            'Q': min(100, Q * 20),  # 5 m³/s = 100
            'CO2': min(100, CO2 / 50),  # 5000 ppm = 100
            'geometry': geometry_score,
            'F': f_dev
        }
        
        # Weighted total
        weighted_total = sum(scores[k] * self.weights[k] for k in self.weights.keys())
        
        # Convert to stability score (100 - risk)
        stability = max(0, 100 - weighted_total)
        
        return {
            'stability': round(stability, 1),
            'risk_components': scores,
            'weights_used': self.weights
        }
    
    def analyze_passages(self, passages: List[Dict]) -> Dict:
        """Complete analysis of multiple passages"""
        
        results = {
            'timestamp': datetime.now().isoformat(),
            'n_passages': len(passages),
            'passages': [],
            'mrdi_analysis': self.calculate_max_risk_dominance(passages),
            'alerts': [],
            'recommendations': []
        }
        
        for passage in passages:
            # Make a copy to avoid modifying original
            passage_copy = passage.copy()
            
            # Apply threshold logic
            auto_result = self.apply_threshold_logic(passage_copy)
            passage_copy['auto_classification'] = auto_result['auto_classification']
            passage_copy['alert_color'] = auto_result['color']
            passage_copy['alert_reason'] = auto_result['reason']
            passage_copy['alert_action'] = auto_result['action']
            passage_copy['alert_priority'] = auto_result['priority']
            
            # Add to results
            results['passages'].append(passage_copy)
            
            # Collect alerts (only IMMEDIATE and HIGH priority)
            if auto_result['priority'] in ['IMMEDIATE', 'HIGH']:
                results['alerts'].append({
                    'passage': passage_copy['name'],
                    'level': auto_result['auto_classification'],
                    'color': auto_result['color'],
                    'reason': auto_result['reason'],
                    'action': auto_result['action'],
                    'priority': auto_result['priority']
                })
        
        # Generate system-wide recommendations
        if results['mrdi_analysis']['mrdi'] < 40:
            results['recommendations'].append({
                'level': 'CRITICAL',
                'message': 'System-wide risk detected - review all passages',
                'action': 'Consider suspending non-essential operations'
            })
        
        if any(a['priority'] == 'IMMEDIATE' for a in results['alerts']):
            results['recommendations'].append({
                'level': 'IMMEDIATE',
                'message': 'Immediate action required for high-risk passages',
                'action': 'Follow evacuation protocols for affected areas'
            })
        
        return results


class EnhancedReporter:
    """Enhanced reporting with MRDI and threshold logic"""
    
    def __init__(self):
        self.engine = RiskAssessmentEngine()
    
    def generate_enhanced_report(self, passages: List[Dict]) -> str:
        """Generate enhanced report with MRDI and automatic alerts"""
        
        analysis = self.engine.analyze_passages(passages)
        
        report = []
        report.append("="*80)
        report.append("📊 CAVORA ENHANCED RISK ASSESSMENT REPORT")
        report.append("="*80)
        report.append(f"Timestamp: {analysis['timestamp']}")
        report.append(f"Passages Analyzed: {analysis['n_passages']}")
        report.append("")
        
        # MRDI Analysis
        report.append("📈 MAX RISK DOMINANCE INDEX (MRDI)")
        report.append("-"*50)
        report.append(f"MRDI Score: {analysis['mrdi_analysis']['mrdi']}/100")
        report.append(f"Worst-Passage Weighted: {analysis['mrdi_analysis']['wpws']}/100")
        report.append(f"Simple Average: {analysis['mrdi_analysis']['simple_average']}/100")
        report.append(f"Dominant Passage: {analysis['mrdi_analysis']['dominant_passage']}")
        report.append(f"Dominant Risk: {analysis['mrdi_analysis']['dominant_risk']}/100")
        report.append("")
        
        # Alerts Section
        if analysis['alerts']:
            report.append("🚨 ACTIVE ALERTS")
            report.append("-"*50)
            for alert in analysis['alerts']:
                report.append(f"{alert['color']} {alert['passage']}: {alert['level']} [{alert['priority']}]")
                report.append(f"   Reason: {alert['reason']}")
                report.append(f"   Action: {alert['action']}")
                report.append("")
        
        # Detailed Passage Analysis
        report.append("📋 DETAILED PASSAGE ANALYSIS")
        report.append("-"*50)
        
        for passage in analysis['passages']:
            report.append(f"\n--- {passage.get('name', 'Unknown')} ---")
            report.append(f"Location: {passage.get('location', 'N/A')}")
            report.append(f"Status: {passage.get('alert_color', '⚪')} {passage.get('auto_classification', 'UNKNOWN')}")
            report.append(f"  V: {passage.get('V', 0):.2f} m")
            report.append(f"  L: {passage.get('L', 0):.2f} m")
            report.append(f"  F: {passage.get('F', 0):.3f} mm")
            report.append(f"  Q: {passage.get('Q', 0):.2f} m³/s")
            report.append(f"  CO2: {passage.get('CO2', 0)} ppm")
            report.append(f"  CDZ: {passage.get('cdz', 0):.1%}")
            report.append(f"  Stability: {passage.get('stability', 0):.1f}/100")
            if 'alert_reason' in passage and passage['alert_priority'] in ['IMMEDIATE', 'HIGH']:
                report.append(f"  ⚠️ Alert: {passage['alert_reason']}")
        
        # Recommendations
        if analysis['recommendations']:
            report.append("\n✅ SYSTEM RECOMMENDATIONS")
            report.append("-"*50)
            for rec in analysis['recommendations']:
                report.append(f"• {rec['level']}: {rec['message']}")
                report.append(f"  → {rec['action']}")
        
        report.append("\n" + "="*80)
        report.append("END OF REPORT")
        report.append("="*80)
        
        return "\n".join(report)


def main():
    """Test the enhanced system with sample data"""
    
    # Sample passages from today's analysis
    sample_passages = [
        {
            'name': 'Gamma-7',
            'location': 'Vikos Gorge',
            'V': 2.8, 'L': 3.2, 'F': 0.087,
            'Q': 0.15, 'CO2': 850,
            'stability': 91.0,
            'cdz': 0.09
        },
        {
            'name': 'Settore Levante',
            'location': 'Frasassi',
            'V': 4.2, 'L': 4.9, 'F': 0.082,
            'Q': 2.5, 'CO2': 2100,
            'stability': 37.0,
            'cdz': 0.63
        },
        {
            'name': 'Principal',
            'location': 'Ojo Guareña',
            'V': 2.4, 'L': 3.1, 'F': 0.098,
            'Q': 0.1, 'CO2': 700,
            'stability': 79.0,
            'cdz': 0.21
        }
    ]
    
    reporter = EnhancedReporter()
    report = reporter.generate_enhanced_report(sample_passages)
    print(report)
    
    # Save report
    reports_dir = Path(__file__).parent / "reports" / "enhanced"
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = reports_dir / f"enhanced_report_{timestamp}.txt"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report)
    
    print(f"\n✅ Enhanced report saved to: {report_file}")
    
    # Return the analysis results (fixed the NameError)
    analysis_result = reporter.engine.analyze_passages(sample_passages)
    return analysis_result


if __name__ == "__main__":
    result = main()
    print("\n✅ Analysis completed successfully!")
