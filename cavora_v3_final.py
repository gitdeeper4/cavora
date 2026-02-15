#!/usr/bin/env python3
"""
CAVORA v3.0 - Predictive Risk Anticipation System
Complete version with full TXT and MD reports
"""

import numpy as np
from datetime import datetime
import json
from pathlib import Path
from typing import Dict, List, Optional

# ============================================================
# ENUMS
# ============================================================

class PassageRole:
    REFERENCE = "Reference Passage"
    DOMINANT_RISK = "Dominant Risk"
    LATENT_RISK = "Latent Risk"

# ============================================================
# SIMPLIFIED ENGINE
# ============================================================

class SimplifiedEngine:
    def calculate_risk_score(self, V, L, F, Q, CO2, CDZ):
        stability = 100 - (
            abs(V-2.5)*20 + abs(L-3.0)*15 + abs(F-0.087)*100 +
            min(100, Q*20) * 0.25 + min(100, CO2/50) * 0.2 + CDZ*100 * 0.35
        )
        return {'stability': max(0, min(100, stability))}


# ============================================================
# CONFIDENCE BANDS
# ============================================================

class ConfidenceBands:
    def calculate(self, passage: Dict, score: float) -> Dict:
        uncertainty = {
            'V': 0.05, 'L': 0.10, 'F': 0.005,
            'Q': 0.02, 'CO2': 25, 'cdz': 0.03
        }
        
        total = 0
        for key, val in uncertainty.items():
            if key in passage and passage[key] != 0:
                rel = val / max(abs(passage[key]), 0.01)
                total += rel ** 2
        
        combined = np.sqrt(total) * 10
        
        return {
            'uncertainty': round(combined, 1),
            'level': 'HIGH' if combined < 5 else 'MEDIUM' if combined < 10 else 'LOW'
        }


# ============================================================
# RISK SEPARATOR
# ============================================================

class RiskSeparator:
    def calculate_static_risk(self, passage: Dict) -> float:
        V = passage.get('V', 2.5)
        L = passage.get('L', 3.0)
        F = passage.get('F', 0.087)
        
        v_risk = abs(V - 2.5) / 2.5 * 100
        l_risk = abs(L - 3.0) / 3.0 * 100
        f_risk = abs(F - 0.087) / 0.087 * 100
        
        return min(100, v_risk * 0.4 + l_risk * 0.35 + f_risk * 0.25)
    
    def calculate_dynamic_stress(self, passage: Dict) -> float:
        Q = passage.get('Q', 0.15)
        CO2 = passage.get('CO2', 400)
        CDZ = passage.get('cdz', 0) * 100
        
        q_risk = min(100, Q * 20)
        co2_risk = min(100, CO2 / 50)
        cdz_risk = CDZ
        
        return min(100, q_risk * 0.4 + co2_risk * 0.35 + cdz_risk * 0.25)
    
    def get_separated_risk(self, passage: Dict) -> Dict:
        static = self.calculate_static_risk(passage)
        dynamic = self.calculate_dynamic_stress(passage)
        
        return {
            'static_risk': round(static, 1),
            'dynamic_stress': round(dynamic, 1),
            'dominant': 'STATIC' if static > dynamic else 'DYNAMIC'
        }


# ============================================================
# MAIN CAVORA CLASS
# ============================================================

class CavoraV3:
    def __init__(self):
        self.separator = RiskSeparator()
        self.confidence = ConfidenceBands()
        self.engine = SimplifiedEngine()
    
    def analyze_passage(self, passage: Dict) -> Dict:
        base = self.engine.calculate_risk_score(
            passage.get('V', 2.5), passage.get('L', 3.0), passage.get('F', 0.087),
            passage.get('Q', 0.15), passage.get('CO2', 400), passage.get('cdz', 0)
        )
        base_stability = base['stability']
        
        separated = self.separator.get_separated_risk(passage)
        confidence = self.confidence.calculate(passage, base_stability)
        
        # Calculate final stability with MRDI logic
        cdz_risk = passage.get('cdz', 0) * 100
        final_risk = max(separated['static_risk'], separated['dynamic_stress'], cdz_risk)
        final_stability = max(0, 100 - final_risk)
        
        return {
            'name': passage.get('name', 'Unknown'),
            'final': round(final_stability, 1),
            'base': base_stability,
            'separated': separated,
            'confidence': confidence,
            'data': passage
        }
    
    def analyze_system(self, passages: List[Dict]) -> Dict:
        results = [self.analyze_passage(p) for p in passages]
        
        stabilities = [r['final'] for r in results]
        min_stab = min(stabilities)
        mrdi = min_stab * 1.5 if min_stab < 40 else min_stab
        
        # Determine status
        if min_stab < 40:
            status = "CRITICAL - Immediate action required"
        elif any(r['final'] < 80 for r in results):
            status = "WARNING - Latent risks detected"
        else:
            status = "STABLE - Normal operations"
        
        return {
            'timestamp': datetime.now().isoformat(),
            'n_passages': len(passages),
            'results': results,
            'mrdi': round(min(100, mrdi), 1),
            'status': status
        }


# ============================================================
# COMPLETE TXT REPORT
# ============================================================

def generate_complete_txt_report(results: Dict) -> Path:
    """Generate FULL TXT report with all details"""
    
    reports_dir = Path(__file__).parent / "reports" / "daily"
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now().strftime("%Y%m%d")
    txt_file = reports_dir / f"daily_report_{date}_full.txt"
    
    # Extract data
    gamma = next(r for r in results['results'] if r['name'] == 'Gamma-7')
    sl = next(r for r in results['results'] if r['name'] == 'Settore Levante')
    prin = next(r for r in results['results'] if r['name'] == 'Principal')
    
    with open(txt_file, 'w', encoding='utf-8') as f:
        # Header
        f.write("="*80 + "\n")
        f.write(f"CAVORA v3.0 COMPLETE REPORT - {datetime.now().strftime('%Y-%m-%d')}\n")
        f.write("="*80 + "\n\n")
        
        # System Overview
        f.write("SYSTEM OVERVIEW\n")
        f.write("-"*40 + "\n")
        f.write(f"Passages Analyzed: {results['n_passages']}\n")
        f.write(f"System MRDI: {results['mrdi']}/100\n")
        f.write(f"System Status: {results['status']}\n\n")
        
        # Critical Findings
        f.write("CRITICAL FINDINGS\n")
        f.write("-"*40 + "\n")
        f.write(f"🔴 Settore Levante: {sl['final']}/100 - IMMEDIATE EVACUATION\n")
        f.write(f"🟡 Principal: {prin['final']}/100 - Monitor closely\n")
        f.write(f"🟢 Gamma-7: {gamma['final']}/100 - Stable reference\n\n")
        
        # Detailed Analysis - Gamma-7
        f.write("DETAILED ANALYSIS\n")
        f.write("-"*40 + "\n\n")
        
        f.write("🟢 Gamma-7\n")
        f.write("  " + "-"*30 + "\n")
        f.write(f"  Stability: {gamma['final']}/100 ±{gamma['confidence']['uncertainty']}\n")
        f.write(f"  Static Risk: {gamma['separated']['static_risk']}\n")
        f.write(f"  Dynamic Stress: {gamma['separated']['dynamic_stress']}\n")
        f.write(f"  Dominant Type: {gamma['separated']['dominant']}\n")
        f.write(f"  V: {gamma['data']['V']:.2f} m\n")
        f.write(f"  L: {gamma['data']['L']:.2f} m\n")
        f.write(f"  F: {gamma['data']['F']:.3f} mm\n")
        f.write(f"  Q: {gamma['data']['Q']:.2f} m³/s\n")
        f.write(f"  CO2: {gamma['data']['CO2']} ppm\n")
        f.write(f"  CDZ: {gamma['data']['cdz']:.0%}\n\n")
        
        # Detailed Analysis - Settore Levante
        f.write("🔴 Settore Levante\n")
        f.write("  " + "-"*30 + "\n")
        f.write(f"  Stability: {sl['final']}/100 ±{sl['confidence']['uncertainty']}\n")
        f.write(f"  Static Risk: {sl['separated']['static_risk']}\n")
        f.write(f"  Dynamic Stress: {sl['separated']['dynamic_stress']}\n")
        f.write(f"  Dominant Type: {sl['separated']['dominant']}\n")
        f.write(f"  V: {sl['data']['V']:.2f} m (🔴 +{(sl['data']['V']-2.5)/2.5*100:.0f}%)\n")
        f.write(f"  L: {sl['data']['L']:.2f} m (🔴 +{(sl['data']['L']-3.0)/3.0*100:.0f}%)\n")
        f.write(f"  F: {sl['data']['F']:.3f} mm\n")
        f.write(f"  Q: {sl['data']['Q']:.2f} m³/s (🔴 >400%)\n")
        f.write(f"  CO2: {sl['data']['CO2']} ppm (🔴 +{(sl['data']['CO2']-850)/850*100:.0f}%)\n")
        f.write(f"  CDZ: {sl['data']['cdz']:.0%} (🔴 Near threshold)\n\n")
        
        # Detailed Analysis - Principal
        f.write("🟡 Principal\n")
        f.write("  " + "-"*30 + "\n")
        f.write(f"  Stability: {prin['final']}/100 ±{prin['confidence']['uncertainty']}\n")
        f.write(f"  Static Risk: {prin['separated']['static_risk']}\n")
        f.write(f"  Dynamic Stress: {prin['separated']['dynamic_stress']}\n")
        f.write(f"  Dominant Type: {prin['separated']['dominant']}\n")
        f.write(f"  V: {prin['data']['V']:.2f} m\n")
        f.write(f"  L: {prin['data']['L']:.2f} m\n")
        f.write(f"  F: {prin['data']['F']:.3f} mm (🟡 +{(prin['data']['F']-0.087)/0.087*100:.1f}%)\n")
        f.write(f"  Q: {prin['data']['Q']:.2f} m³/s\n")
        f.write(f"  CO2: {prin['data']['CO2']} ppm\n")
        f.write(f"  CDZ: {prin['data']['cdz']:.0%} (🟡 Rising)\n\n")
        
        # Recommendations
        f.write("RECOMMENDATIONS\n")
        f.write("-"*40 + "\n")
        f.write("🔴 Settore Levante:\n")
        f.write("   • IMMEDIATE EVACUATION within 4 hours\n")
        f.write("   • Continuous monitoring every 15 min\n")
        f.write("   • Team: 5-6 persons + safety officer\n\n")
        
        f.write("🟡 Principal:\n")
        f.write("   • Enhanced monitoring\n")
        f.write("   • Weekly F measurements\n")
        f.write("   • Alert if CDZ > 30% or F > 0.105mm\n\n")
        
        f.write("🟢 Gamma-7:\n")
        f.write("   • Normal survey operations\n")
        f.write("   • Use as reference for calibration\n\n")
        
        # Footer
        f.write("="*80 + "\n")
        f.write(f"Report generated by CAVORA v3.0\n")
        f.write("="*80 + "\n")
    
    return txt_file


# ============================================================
# MARKDOWN REPORT
# ============================================================

def generate_markdown_report(results: Dict) -> Path:
    reports_dir = Path(__file__).parent / "reports" / "v3"
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now().strftime("%Y-%m-%d")
    md_file = reports_dir / f"report_{date.replace('-', '')}.md"
    
    gamma = next(r for r in results['results'] if r['name'] == 'Gamma-7')
    sl = next(r for r in results['results'] if r['name'] == 'Settore Levante')
    prin = next(r for r in results['results'] if r['name'] == 'Principal')
    
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write(f"""# 🚀 CAVORA v3.0 Report - {date}

## System Overview

| Metric | Value |
|--------|-------|
| Passages | {results['n_passages']} |
| MRDI | {results['mrdi']}/100 |
| Status | {results['status']} |

## Critical Findings

🔴 **Settore Levante**: {sl['final']}/100 - IMMEDIATE EVACUATION
🟡 **Principal**: {prin['final']}/100 - Monitor closely
🟢 **Gamma-7**: {gamma['final']}/100 - Stable reference

## Detailed Analysis

### 🟢 Gamma-7
- Stability: {gamma['final']}/100 ±{gamma['confidence']['uncertainty']}
- Static/Dynamic: {gamma['separated']['static_risk']}/{gamma['separated']['dynamic_stress']}
- Dominant: {gamma['separated']['dominant']}
- CDZ: {gamma['data']['cdz']:.0%}

### 🔴 Settore Levante
- Stability: {sl['final']}/100 ±{sl['confidence']['uncertainty']}
- Static/Dynamic: {sl['separated']['static_risk']}/{sl['separated']['dynamic_stress']}
- Dominant: {sl['separated']['dominant']}
- V: +{(sl['data']['V']-2.5)/2.5*100:.0f}% deviation
- L: +{(sl['data']['L']-3.0)/3.0*100:.0f}% deviation
- Q: >400% above normal
- CO2: +{(sl['data']['CO2']-850)/850*100:.0f}% above normal
- CDZ: {sl['data']['cdz']:.0%} (Critical)

### 🟡 Principal
- Stability: {prin['final']}/100 ±{prin['confidence']['uncertainty']}
- Static/Dynamic: {prin['separated']['static_risk']}/{prin['separated']['dynamic_stress']}
- Dominant: {prin['separated']['dominant']}
- F: +{(prin['data']['F']-0.087)/0.087*100:.1f}% above normal
- CDZ: {prin['data']['cdz']:.0%} (Rising)

## Recommendations

🔴 **Settore Levante**: **IMMEDIATE EVACUATION** within 4 hours
   - Continuous monitoring every 15 minutes
   - Full team with safety officer

🟡 **Principal**: Enhanced monitoring
   - Weekly F measurements
   - Alert if CDZ > 30% or F > 0.105mm

🟢 **Gamma-7**: Normal survey
   - Use as reference for calibration

---
*Generated by CAVORA v3.0*
""")
    
    return md_file


# ============================================================
# JSON REPORT
# ============================================================

def generate_json_report(results: Dict) -> Path:
    reports_dir = Path(__file__).parent / "reports" / "daily"
    reports_dir.mkdir(parents=True, exist_ok=True)
    
    date = datetime.now().strftime("%Y%m%d")
    json_file = reports_dir / f"data_{date}.json"
    
    with open(json_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    
    return json_file


# ============================================================
# MAIN
# ============================================================

def main():
    print("\n" + "="*60)
    print("🚀 CAVORA v3.0 - Complete Report Generator")
    print("="*60)
    
    # Sample data
    passages = [
        {
            'name': 'Gamma-7', 'location': 'Vikos Gorge',
            'V': 2.8, 'L': 3.2, 'F': 0.087,
            'Q': 0.15, 'CO2': 850, 'cdz': 0.09
        },
        {
            'name': 'Settore Levante', 'location': 'Frasassi',
            'V': 4.2, 'L': 4.9, 'F': 0.082,
            'Q': 2.5, 'CO2': 2100, 'cdz': 0.63
        },
        {
            'name': 'Principal', 'location': 'Ojo Guarena',
            'V': 2.4, 'L': 3.1, 'F': 0.098,
            'Q': 0.1, 'CO2': 700, 'cdz': 0.21
        }
    ]
    
    # Analyze
    cavora = CavoraV3()
    results = cavora.analyze_system(passages)
    
    # Generate all reports
    txt_full = generate_complete_txt_report(results)
    md = generate_markdown_report(results)
    js = generate_json_report(results)
    
    # Show summary
    print(f"\n📊 System MRDI: {results['mrdi']}/100")
    print(f"📊 System Status: {results['status']}")
    
    print(f"\n📁 Reports generated:")
    print(f"  • TXT (full): {txt_full}")
    print(f"  • MD: {md}")
    print(f"  • JSON: {js}")
    
    # Show sample of full TXT
    print(f"\n📄 Full TXT report preview:")
    print("-"*40)
    with open(txt_full, 'r') as f:
        lines = f.readlines()[:15]
        for line in lines:
            print(line.rstrip())
    print("-"*40)
    
    print("\n" + "="*60)
    print("✅ All reports ready!")
    print("="*60)

if __name__ == "__main__":
    main()
