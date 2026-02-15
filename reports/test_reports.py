#!/usr/bin/env python3
"""
Simple test script for reports system
"""

from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from reports.generate_reports import ReportsSystem

def main():
    """Test the reports system"""
    print("="*70)
    print("📋 Testing CAVORA Reports System")
    print("="*70)
    
    # Initialize reports system
    rs = ReportsSystem()
    
    # Sample passage data
    test_passages = [
        {
            'name': 'Main Passage',
            'location': 'Test Cave',
            'V': 2.5, 'L': 3.0, 'F': 0.087,
            'Q': 0.1, 'CO2': 450,
            'stability': 95.0,
            'cdz': 0.05,
            'status': 'STABLE',
            'action': 'Normal operations'
        },
        {
            'name': 'Deep Section',
            'location': 'Test Cave',
            'V': 4.5, 'L': 5.0, 'F': 0.075,
            'Q': 3.2, 'CO2': 3200,
            'stability': 28.5,
            'cdz': 0.72,
            'status': 'HIGH RISK',
            'action': 'Immediate evacuation'
        }
    ]
    
    # Generate reports
    print("\n📊 Generating reports...")
    
    # Daily report
    daily_file = rs.generate_daily_report(test_passages)
    print(f"  ✅ Daily: {daily_file.name}")
    
    # Check alerts
    for passage in test_passages:
        alerts = rs.check_alerts(passage)
        if alerts:
            print(f"  🚨 Alerts for {passage['name']}: {len(alerts)}")
            alert_file = rs.generate_alert(passage)
            if alert_file:
                print(f"     → {alert_file.name}")
    
    # Show report locations
    print("\n📁 Report files created:")
    print(f"  reports/daily/")
    for f in rs.daily_dir.glob("*.txt"):
        print(f"    📄 {f.name}")
    
    print(f"\n  reports/alerts/")
    for f in rs.alerts_dir.glob("*.txt"):
        print(f"    ⚠️ {f.name}")
    
    print("\n" + "="*70)
    print("✅ Test complete!")
    print("="*70)

if __name__ == "__main__":
    main()
