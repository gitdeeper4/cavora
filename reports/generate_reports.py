#!/usr/bin/env python3
"""
CAVORA Integrated Reporting System
Supports daily, weekly, monthly reports and alerts
All paths are relative for easy GitLab deployment
"""

import os
import json
import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Tuple
import sys

# Add relative path to project
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from cavora_complete import analyze_passage, CoupledVLFOscillatorAdvanced
except ImportError:
    print("⚠️ Warning: cavora_complete not found, using simplified version")
    # Simplified version if main module not available

class ReportsSystem:
    """Reports management system with relative paths"""
    
    def __init__(self):
        # Relative paths - all reports accessible from any location
        self.base_dir = Path(__file__).parent
        self.daily_dir = self.base_dir / "daily"
        self.weekly_dir = self.base_dir / "weekly"
        self.monthly_dir = self.base_dir / "monthly"
        self.alerts_dir = self.base_dir / "alerts"
        self.archive_dir = self.base_dir / "archive"
        self.templates_dir = self.base_dir / "templates"
        
        # Create directories if they don't exist
        for dir_path in [self.daily_dir, self.weekly_dir, self.monthly_dir, 
                        self.alerts_dir, self.archive_dir, self.templates_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
    
    def get_current_time(self) -> datetime.datetime:
        """Get current time"""
        return datetime.datetime.now()
    
    def format_date(self, dt: Optional[datetime.datetime] = None) -> str:
        """Format date as YYYY-MM-DD"""
        if dt is None:
            dt = self.get_current_time()
        return dt.strftime("%Y-%m-%d")
    
    def format_datetime(self, dt: Optional[datetime.datetime] = None) -> str:
        """Format datetime as YYYY-MM-DD HH:MM:SS"""
        if dt is None:
            dt = self.get_current_time()
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    
    def get_week_number(self, dt: Optional[datetime.datetime] = None) -> Tuple[int, int]:
        """Get year and week number"""
        if dt is None:
            dt = self.get_current_time()
        return dt.year, dt.isocalendar()[1]
    
    def get_month_str(self, dt: Optional[datetime.datetime] = None) -> str:
        """Get year-month string"""
        if dt is None:
            dt = self.get_current_time()
        return dt.strftime("%Y-%m")
    
    # ============================================================
    # Daily Reports
    # ============================================================
    
    def generate_daily_report(self, passages_data: List[Dict[str, Any]]) -> Path:
        """Generate daily report in TXT format"""
        now = self.get_current_time()
        date_str = self.format_date(now)
        filename = self.daily_dir / f"daily_report_{date_str}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write(f"📋 DAILY REPORT - {date_str}\n")
            f.write("CAVORA Cave Passage Stability Analysis System\n")
            f.write("="*70 + "\n\n")
            
            # General statistics
            f.write("📊 TODAY'S STATISTICS:\n")
            f.write("-"*40 + "\n")
            f.write(f"Passages Analyzed: {len(passages_data)}\n")
            
            if passages_data:
                avg_stability = sum(p['stability'] for p in passages_data) / len(passages_data)
                f.write(f"Average Stability: {avg_stability:.1f}/100\n")
                
                # Risk distribution
                critical = sum(1 for p in passages_data if p['stability'] < 20)
                high_risk = sum(1 for p in passages_data if 20 <= p['stability'] < 40)
                unstable = sum(1 for p in passages_data if 40 <= p['stability'] < 60)
                caution = sum(1 for p in passages_data if 60 <= p['stability'] < 80)
                stable = sum(1 for p in passages_data if p['stability'] >= 80)
                
                f.write(f"\nRisk Distribution:\n")
                f.write(f"  ⚫ CRITICAL (0-19): {critical}\n")
                f.write(f"  🔴 HIGH RISK (20-39): {high_risk}\n")
                f.write(f"  🟠 UNSTABLE (40-59): {unstable}\n")
                f.write(f"  🟡 CAUTION (60-79): {caution}\n")
                f.write(f"  🟢 STABLE (80-100): {stable}\n")
                
                f.write(f"\n📋 DETAILED PASSAGE ANALYSIS:\n")
                f.write("-"*40 + "\n")
                
                for i, passage in enumerate(passages_data, 1):
                    f.write(f"\n--- Passage {i}: {passage.get('name', 'Unknown')} ---\n")
                    f.write(f"  Location: {passage.get('location', 'N/A')}\n")
                    f.write(f"  V: {passage.get('V', 0):.2f} m\n")
                    f.write(f"  L: {passage.get('L', 0):.2f} m\n")
                    f.write(f"  F: {passage.get('F', 0):.3f} mm\n")
                    f.write(f"  Q: {passage.get('Q', 0):.2f} m³/s\n")
                    f.write(f"  CO2: {passage.get('CO2', 0)} ppm\n")
                    f.write(f"  Stability Score: {passage.get('stability', 0):.1f}/100\n")
                    f.write(f"  CDZ Proximity: {passage.get('cdz', 0):.1%}\n")
                    f.write(f"  Status: {passage.get('status', 'Unknown')}\n")
                    f.write(f"  Recommended Action: {passage.get('action', 'Monitor')}\n")
        
        # Also save as JSON for data processing
        json_filename = self.daily_dir / f"daily_report_{date_str}.json"
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump({
                'date': date_str,
                'timestamp': self.format_datetime(),
                'passages': passages_data,
                'summary': {
                    'total': len(passages_data),
                    'avg_stability': avg_stability if passages_data else 0,
                    'critical': critical if passages_data else 0,
                    'high_risk': high_risk if passages_data else 0,
                    'unstable': unstable if passages_data else 0,
                    'caution': caution if passages_data else 0,
                    'stable': stable if passages_data else 0
                }
            }, f, indent=2)
        
        return filename
    
    # ============================================================
    # Weekly Reports
    # ============================================================
    
    def generate_weekly_report(self, week_data: List[Dict[str, Any]]) -> Path:
        """Generate weekly report from daily data"""
        now = self.get_current_time()
        year, week = self.get_week_number(now)
        filename = self.weekly_dir / f"weekly_report_{year}_week{week:02d}.txt"
        
        # Calculate weekly statistics
        total_passages = sum(d.get('total', 0) for d in week_data)
        avg_stability = sum(d.get('avg_stability', 0) for d in week_data) / len(week_data) if week_data else 0
        
        # Aggregate risks
        total_critical = sum(d.get('critical', 0) for d in week_data)
        total_high = sum(d.get('high_risk', 0) for d in week_data)
        total_unstable = sum(d.get('unstable', 0) for d in week_data)
        total_caution = sum(d.get('caution', 0) for d in week_data)
        total_stable = sum(d.get('stable', 0) for d in week_data)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write(f"📊 WEEKLY REPORT - Year {year}, Week {week}\n")
            f.write("CAVORA Cave Passage Stability Analysis System\n")
            f.write("="*70 + "\n\n")
            
            f.write("📈 WEEKLY SUMMARY:\n")
            f.write("-"*40 + "\n")
            f.write(f"Total Passages Analyzed: {total_passages}\n")
            f.write(f"Average Stability: {avg_stability:.1f}/100\n")
            f.write(f"Days with Data: {len(week_data)}/7\n\n")
            
            f.write("⚠️ RISK ACCUMULATION:\n")
            f.write("-"*40 + "\n")
            f.write(f"⚫ CRITICAL events: {total_critical}\n")
            f.write(f"🔴 HIGH RISK events: {total_high}\n")
            f.write(f"🟠 UNSTABLE events: {total_unstable}\n")
            f.write(f"🟡 CAUTION events: {total_caution}\n")
            f.write(f"🟢 STABLE events: {total_stable}\n\n")
            
            f.write("📅 DAILY BREAKDOWN:\n")
            f.write("-"*40 + "\n")
            for day in week_data:
                f.write(f"\n{day['date']}:\n")
                f.write(f"  Passages: {day['total']}\n")
                f.write(f"  Avg Stability: {day['avg_stability']:.1f}\n")
                f.write(f"  Critical: {day['critical']}\n")
        
        return filename
    
    # ============================================================
    # Monthly Reports
    # ============================================================
    
    def generate_monthly_report(self, month_data: List[Dict[str, Any]]) -> Path:
        """Generate monthly report from weekly data"""
        now = self.get_current_time()
        month_str = self.get_month_str(now)
        filename = self.monthly_dir / f"monthly_report_{month_str}.txt"
        
        # Calculate monthly statistics
        total_passages = sum(w.get('total', 0) for w in month_data)
        avg_stability = sum(w.get('avg_stability', 0) for w in month_data) / len(month_data) if month_data else 0
        
        # Identify trends
        stabilities = [w.get('avg_stability', 0) for w in month_data]
        if len(stabilities) > 1:
            trend = stabilities[-1] - stabilities[0]
            trend_desc = "IMPROVING" if trend > 2 else "DEGRADING" if trend < -2 else "STABLE"
        else:
            trend = 0
            trend_desc = "INSUFFICIENT DATA"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write(f"📈 MONTHLY REPORT - {month_str}\n")
            f.write("CAVORA Cave Passage Stability Analysis System\n")
            f.write("="*70 + "\n\n")
            
            f.write("📊 MONTHLY SUMMARY:\n")
            f.write("-"*40 + "\n")
            f.write(f"Total Passages Analyzed: {total_passages}\n")
            f.write(f"Average Stability: {avg_stability:.1f}/100\n")
            f.write(f"Weeks with Data: {len(month_data)}/4\n\n")
            
            f.write("📈 TREND ANALYSIS:\n")
            f.write("-"*40 + "\n")
            f.write(f"Monthly Trend: {trend_desc} ({trend:+.1f})\n\n")
            
            f.write("📅 WEEKLY BREAKDOWN:\n")
            f.write("-"*40 + "\n")
            for week in month_data:
                f.write(f"\nWeek {week['week']}: {week['avg_stability']:.1f} avg ({week['total']} passages)\n")
        
        return filename
    
    # ============================================================
    # Alerts System
    # ============================================================
    
    def check_alerts(self, passage: Dict[str, Any]) -> List[Dict[str, str]]:
        """Check for alert conditions"""
        alerts = []
        stability = passage.get('stability', 100)
        cdz = passage.get('cdz', 0)
        Q = passage.get('Q', 0)
        CO2 = passage.get('CO2', 400)
        
        # Critical stability alert
        if stability < 20:
            alerts.append({
                'level': 'CRITICAL',
                'type': 'STABILITY',
                'message': f"CRITICAL stability ({stability:.1f}/100) - IMMEDIATE EVACUATION",
                'color': '⚫',
                'action': 'Evacuate immediately'
            })
        elif stability < 40:
            alerts.append({
                'level': 'HIGH',
                'type': 'STABILITY',
                'message': f"HIGH RISK stability ({stability:.1f}/100) - Prepare to evacuate",
                'color': '🔴',
                'action': 'Prepare for evacuation'
            })
        
        # CDZ alert
        if cdz > 0.8:
            alerts.append({
                'level': 'CRITICAL',
                'type': 'CDZ',
                'message': f"ACTIVE CDZ detected (proximity: {cdz:.0%})",
                'color': '⚫',
                'action': 'Activate CDZ protocol'
            })
        elif cdz > 0.6:
            alerts.append({
                'level': 'HIGH',
                'type': 'CDZ',
                'message': f"CDZ approaching (proximity: {cdz:.0%})",
                'color': '🔴',
                'action': 'Enhanced monitoring'
            })
        
        # Flood alert
        if Q > 5.0:
            alerts.append({
                'level': 'CRITICAL',
                'type': 'FLOOD',
                'message': f"CRITICAL flood level (Q={Q:.1f} m³/s)",
                'color': '⚫',
                'action': 'Immediate evacuation'
            })
        elif Q > 2.0:
            alerts.append({
                'level': 'HIGH',
                'type': 'FLOOD',
                'message': f"HIGH flood risk (Q={Q:.1f} m³/s)",
                'color': '🔴',
                'action': 'Prepare to evacuate'
            })
        elif Q > 0.5:
            alerts.append({
                'level': 'WARNING',
                'type': 'FLOOD',
                'message': f"Elevated water flow (Q={Q:.1f} m³/s)",
                'color': '🟡',
                'action': 'Monitor closely'
            })
        
        # CO2 alert
        if CO2 > 5000:
            alerts.append({
                'level': 'CRITICAL',
                'type': 'CO2',
                'message': f"DANGEROUS CO2 level ({CO2} ppm)",
                'color': '⚫',
                'action': 'Immediate evacuation'
            })
        elif CO2 > 2000:
            alerts.append({
                'level': 'HIGH',
                'type': 'CO2',
                'message': f"HIGH CO2 level ({CO2} ppm)",
                'color': '🔴',
                'action': 'Use respiratory protection'
            })
        elif CO2 > 1000:
            alerts.append({
                'level': 'WARNING',
                'type': 'CO2',
                'message': f"Elevated CO2 ({CO2} ppm)",
                'color': '🟡',
                'action': 'Monitor air quality'
            })
        
        return alerts
    
    def generate_alert(self, passage: Dict[str, Any]) -> Optional[Path]:
        """Generate alert file if conditions are critical"""
        alerts = self.check_alerts(passage)
        
        if not alerts:
            return None
        
        now = self.get_current_time()
        timestamp = self.format_datetime(now).replace(':', '-').replace(' ', '_')
        filename = self.alerts_dir / f"alert_{timestamp}_{passage.get('name', 'unknown')}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("="*70 + "\n")
            f.write("🚨 CAVORA ALERT SYSTEM\n")
            f.write("="*70 + "\n\n")
            
            f.write(f"Time: {self.format_datetime(now)}\n")
            f.write(f"Location: {passage.get('location', 'Unknown')}\n")
            f.write(f"Passage: {passage.get('name', 'Unknown')}\n\n")
            
            f.write("⚠️ ACTIVE ALERTS:\n")
            f.write("-"*40 + "\n")
            
            for alert in alerts:
                f.write(f"\n{alert['color']} {alert['level']} - {alert['type']}\n")
                f.write(f"  Message: {alert['message']}\n")
                f.write(f"  Action Required: {alert['action']}\n")
            
            f.write("\n" + "="*70 + "\n")
            f.write("IMMEDIATE ACTION REQUIRED\n")
            f.write("="*70 + "\n")
        
        return filename
    
    # ============================================================
    # Archive Management
    # ============================================================
    
    def archive_old_reports(self, days_old: int = 30):
        """Move old reports to archive"""
        now = self.get_current_time()
        cutoff = now - datetime.timedelta(days=days_old)
        
        for report_dir in [self.daily_dir, self.weekly_dir, self.monthly_dir, self.alerts_dir]:
            for file_path in report_dir.glob("*.txt"):
                # Get file modification time
                mtime = datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
                if mtime < cutoff:
                    # Move to archive
                    archive_path = self.archive_dir / file_path.name
                    file_path.rename(archive_path)
        
        # Also archive JSON files
        for file_path in self.daily_dir.glob("*.json"):
            mtime = datetime.datetime.fromtimestamp(file_path.stat().st_mtime)
            if mtime < cutoff:
                archive_path = self.archive_dir / file_path.name
                file_path.rename(archive_path)
    
    # ============================================================
    # Report Generation Examples
    # ============================================================
    
    def generate_sample_reports(self):
        """Generate sample reports for testing"""
        print("\n" + "="*70)
        print("📋 Generating Sample Reports")
        print("="*70)
        
        # Sample passage data
        sample_passages = [
            {
                'name': 'Gamma-7',
                'location': 'Vikos Gorge',
                'V': 2.8, 'L': 3.2, 'F': 0.087,
                'Q': 0.15, 'CO2': 850,
                'stability': 91.0,
                'cdz': 0.09,
                'status': 'STABLE',
                'action': 'Normal survey'
            },
            {
                'name': 'Settore Levante',
                'location': 'Frasassi',
                'V': 4.2, 'L': 4.9, 'F': 0.082,
                'Q': 2.5, 'CO2': 2100,
                'stability': 37.0,
                'cdz': 0.63,
                'status': 'HIGH RISK',
                'action': 'Prepare evacuation'
            },
            {
                'name': 'Principal',
                'location': 'Ojo Guareña',
                'V': 2.4, 'L': 3.1, 'F': 0.098,
                'Q': 0.1, 'CO2': 700,
                'stability': 79.0,
                'cdz': 0.21,
                'status': 'CAUTION',
                'action': 'Enhanced monitoring'
            }
        ]
        
        # Generate daily report
        daily_file = self.generate_daily_report(sample_passages)
        print(f"✅ Daily report: {daily_file}")
        
        # Generate alerts for critical passages
        for passage in sample_passages:
            alert_file = self.generate_alert(passage)
            if alert_file:
                print(f"🚨 Alert generated: {alert_file}")
        
        # Generate weekly report (sample)
        week_data = [
            {'date': '2026-02-08', 'total': 5, 'avg_stability': 78.5, 
             'critical': 0, 'high_risk': 1, 'unstable': 0, 'caution': 2, 'stable': 2},
            {'date': '2026-02-09', 'total': 7, 'avg_stability': 75.2,
             'critical': 0, 'high_risk': 1, 'unstable': 1, 'caution': 3, 'stable': 2},
            {'date': '2026-02-10', 'total': 6, 'avg_stability': 71.8,
             'critical': 0, 'high_risk': 2, 'unstable': 1, 'caution': 2, 'stable': 1},
            {'date': '2026-02-11', 'total': 8, 'avg_stability': 68.4,
             'critical': 1, 'high_risk': 2, 'unstable': 2, 'caution': 2, 'stable': 1},
            {'date': '2026-02-12', 'total': 5, 'avg_stability': 72.3,
             'critical': 0, 'high_risk': 1, 'unstable': 1, 'caution': 2, 'stable': 1},
            {'date': '2026-02-13', 'total': 6, 'avg_stability': 74.6,
             'critical': 0, 'high_risk': 1, 'unstable': 1, 'caution': 3, 'stable': 1},
            {'date': '2026-02-14', 'total': 3, 'avg_stability': 69.0,
             'critical': 0, 'high_risk': 1, 'unstable': 0, 'caution': 1, 'stable': 1}
        ]
        
        weekly_file = self.generate_weekly_report(week_data)
        print(f"✅ Weekly report: {weekly_file}")
        
        # Generate monthly report (sample)
        month_data = [
            {'week': 6, 'total': 35, 'avg_stability': 74.2},
            {'week': 7, 'total': 42, 'avg_stability': 72.8},
            {'week': 8, 'total': 38, 'avg_stability': 70.5},
            {'week': 9, 'total': 40, 'avg_stability': 69.1}
        ]
        
        monthly_file = self.generate_monthly_report(month_data)
        print(f"✅ Monthly report: {monthly_file}")
        
        print("\n📁 Report locations (relative paths):")
        print(f"  Daily:   reports/daily/")
        print(f"  Weekly:  reports/weekly/")
        print(f"  Monthly: reports/monthly/")
        print(f"  Alerts:  reports/alerts/")
        print(f"  Archive: reports/archive/")
        
        return True


# ============================================================
# Main execution
# ============================================================

if __name__ == "__main__":
    reports = ReportsSystem()
    reports.generate_sample_reports()
    
    print("\n" + "="*70)
    print("✅ Reports system ready!")
    print("="*70)
    print("\nTo generate custom reports:")
    print("  from reports.generate_reports import ReportsSystem")
    print("  rs = ReportsSystem()")
    print("  rs.generate_daily_report(your_passage_data)")
    print("  rs.generate_alert(critical_passage)")
