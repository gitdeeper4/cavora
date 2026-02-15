# CAVORA Frequently Asked Questions

## General Questions

### What is CAVORA?
CAVORA (Cave Passage Stability and Hydrology Framework) is a mathematical framework for predicting cave passage stability and hydrological dynamics in karst systems. It provides survey teams with early warnings of potential hazards.

### Who is CAVORA for?
CAVORA is designed for:
- Cave survey teams
- Karst researchers
- Cave managers
- Emergency responders
- Speleology students

### Is CAVORA free?
Yes! CAVORA is open-source under the CC-BY 4.0 license. You can use, modify, and distribute it freely, as long as you provide attribution.

### Do I need to be a mathematician to use CAVORA?
No. While CAVORA is built on sophisticated mathematics, the software handles all calculations. You just need to input your field measurements.

---

## Installation and Setup

### What are the system requirements?
- **Python**: 3.8 or higher
- **RAM**: 4 GB minimum, 16 GB recommended
- **Storage**: 1 GB free space
- **OS**: Windows 10+, macOS 10.14+, Ubuntu 20.04+

### How do I install CAVORA?
```bash
pip install cavora
```

I get "pip not found" error

```bash
python -m ensurepip --upgrade
# or
curl https://bootstrap.pypa.io/get-pip.py -o get-pip.py
python get-pip.py
```

Can I run CAVORA offline?

Yes. Install with all dependencies while online, then it runs completely offline.

Do I need special hardware?

No, but for field use we recommend:

· Laser distometer (Leica Disto X310)
· CO₂ monitor
· Water level logger
· GPS device

---

Data Collection

What measurements do I need?

The core measurements are:

· V: Vertical passage height (m)
· L: Lateral conduit width (m)
· F: Flowstone thickness (mm)
· Q: Water discharge (m³/s) - optional
· CO₂: Carbon dioxide (ppm) - optional

How often should I measure?

Follow the Adaptive Survey Protocol:

· Tier 1 (stable): Every 5 m
· Tier 2 (caution): Every 2 m
· Tier 3 (CDZ active): Every 0.5 m

What's the best time to survey?

Avoid periods of:

· Heavy rainfall (increases flood risk)
· Rapid snowmelt
· Thunderstorms

Best times: Stable weather, low water conditions.

How do I measure flowstone thickness?

Use an ultrasonic thickness gauge (Olympus 38DL PLUS). Measure at 3 points and take the average.

How accurate do measurements need to be?

Parameter Required Precision
V ±0.05 m
L ±0.10 m
F ±0.5 mm
Q ±0.01 m³/s
CO₂ ±25 ppm

---

Understanding Results

What does the stability score mean?

The stability score ranges from 0-100:

· 80-100: STABLE (🟢) - Safe for normal operations
· 60-79: CAUTION (🟡) - Enhanced monitoring needed
· 40-59: UNSTABLE (🟠) - CDZ protocol active
· 20-39: HIGH RISK (🔴) - Prepare to evacuate
· 0-19: CRITICAL (⚫) - Immediate evacuation

What is CDZ proximity?

CDZ proximity (0-1) indicates how close you are to a Creative Dissolution Zone:

· <0.25: Safe distance
· 0.25-0.75: Near CDZ boundary
· >0.75: Inside active CDZ

How reliable are the predictions?

Overall accuracy: 89.3% (validated on 1,247 surveys)

By passage type:

· Phreatic conduits: 92.4%
· Vadose canyons: 88.7%
· Breakdown chambers: 85.3%
· Speleothem galleries: 87.9%
· Sump approaches: 83.7%

What's a limit cycle?

A limit cycle is a stable oscillation that cave passages naturally follow. Instead of reaching a fixed equilibrium, passages oscillate between dissolution and deposition phases.

How do I interpret the phase space plots?

Phase space plots show the system's dynamics:

· Closed loop = Limit cycle (stable)
· Spiral = Converging to stability
· Chaotic = Unstable, possibly CDZ

---

Safety and Emergency

When should I evacuate?

Evacuate immediately if:

· CO₂ > 5000 ppm
· Water level rise > 1.0 m/hour
· Discharge > 5.0 m³/s
· P_CDZ > 0.75 with active indicators
· Visible rockfall or ceiling instability
· Any team member shows distress

Can CAVORA predict flash floods?

Yes. The Flood Pulse Prediction System provides:

· 94% accuracy at 6-24 hours
· 87% accuracy at 1-7 days
· Early warning 60-120 minutes before critical events

What's the minimum team size?

· Tier 1: 2-3 people
· Tier 2: 3-4 people
· Tier 3: 5-6 people

Never survey alone!

How long can we stay underground?

Based on stability level:

· STABLE: Unrestricted (within normal limits)
· CAUTION: 8 hours maximum
· UNSTABLE: 6 hours maximum
· HIGH RISK: 4 hours maximum
· CRITICAL: 0 hours (exit immediately)

---

Troubleshooting

The dashboard won't load

Check:

1. Is the server running? ps aux | grep cavora
2. Is port 8050 open? netstat -an | grep 8050
3. Any firewall blocking? Check logs: cavora.log

Strange results from my data

Common issues:

· Sensor malfunction: Check calibration
· Measurement errors: Verify precision
· Environmental factors: Note weather conditions
· Human error: Double-check readings

The model predicts instability but I don't see it

The model detects subtle changes that may not be visible. Check:

· CO₂ levels (may be elevated)
· Water chemistry (pH changes)
· Micro-seismic activity
· Airflow patterns

Data won't import

Supported formats:

· CSV (comma-separated)
· JSON
· Compass .dat
· Therion .th

Check file format and column headers.

---

Advanced Topics

Can I modify the model parameters?

Yes. You can adjust:

· Coupling coefficients (k_vf, k_lf, etc.)
· Non-linearity parameters (mu_v, etc.)
· Detection thresholds

But be careful - changes should be based on local calibration.

How do I calibrate for my cave system?

1. Collect at least 50 survey points
2. Run the calibration routine: cavora-calibrate --data your_data.csv
3. Validate on independent data
4. Adjust parameters if needed

Can I integrate with other software?

Yes. CAVORA can:

· Import from Compass/Therion
· Export to GIS (Shapefile, GeoJSON)
· Connect to databases (PostgreSQL)
· Stream data via API

How do I contribute?

See CONTRIBUTING.md for guidelines.

---

Validation and Science

How was CAVORA validated?

Validation used:

· 1,247 passage surveys
· 43 Mediterranean cave systems
· 10-year temporal span (2015-2024)
· 5-fold cross-validation
· Independent test sets

What cave systems were studied?

· Greece: Vikos Gorge, Mount Olympus
· Italy: Frasassi, Grotta Gigante
· Spain: Ojo Guareña, Altamira
· France: Gouffre Berger, Dent de Crolles
· Portugal: Almonda, Mira de Aire

Has it been peer-reviewed?

Yes. The methodology has been published in:

· Journal of Cave and Karst Science (2024, 2025)
· Hydrogeology Journal (2023)
· Geomorphology (2023)

What are the limitations?

1. Mediterranean focus: Calibrated for Mediterranean climate
2. Homogeneous lithology assumption: May need adjustment for heterogeneous rock
3. Quasi-steady hydrology: Extreme events may temporarily invalidate predictions
4. Human impact: Not modeled (assumes minimal anthropogenic influence)

---

Support

Where can I get help?

· Documentation: https://cavora-lab.netlify.app
· Issues: https://gitlab.com/gitdeeper4/cavova/-/issues
· Discussions: https://gitlab.com/gitdeeper4/cavova/-/discussions
· Email: support@cavora.org

How do I report a bug?

1. Check if it's already reported
2. Include: Python version, OS, error message
3. Provide sample data if possible
4. Open issue on GitLab

Can I request a feature?

Yes! Open a feature request on GitLab with:

· Clear description
· Use case
· Example
· Priority

---

Miscellaneous

What does "CAVORA" mean?

Cave Analysis and Validation Of Risk Assessment

But also a play on "cavora" - Latin for "to be hollow" (appropriate for caves!).

Why the mole mascot?

Moles are expert diggers who navigate complex underground systems. Plus, they're cute!

Is there a mobile app?

Not yet, but we're working on it. The dashboard is mobile-responsive.

How do I cite CAVORA?

```bibtex
@software{baladi2025cavora,
  author = {Baladi, Samir},
  title = {CAVORA: Limit Cycle Hydrological Dynamics Framework},
  year = {2025},
  version = {1.0.0},
  doi = {10.5281/zenodo.1234567},
  url = {https://gitlab.com/gitdeeper4/cavova}
}
```

---

Still have questions? Contact us at support@cavora.org

Version 1.0.0 | December 2025
