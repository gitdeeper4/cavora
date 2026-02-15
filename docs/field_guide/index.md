# CAVORA Field Guide

## Table of Contents

1. [Introduction](#introduction)
2. [Equipment Setup](#equipment-setup)
3. [Survey Procedures](#survey-procedures)
4. [Data Collection](#data-collection)
5. [Safety Protocols](#safety-protocols)
6. [Emergency Procedures](#emergency-procedures)
7. [Data Validation](#data-validation)
8. [Troubleshooting](#troubleshooting)

## Introduction

This field guide provides practical instructions for using CAVORA during cave surveys. It covers equipment setup, data collection procedures, safety protocols, and emergency response.

## Equipment Setup

### Required Equipment

#### Survey Tools
- Laser distometer (Leica Disto X310 or equivalent)
- Tape measure (50m fiberglass)
- Compass/clinometer (Suunto MC-2)
- Passage width gauge
- Ultrasonic thickness gauge for flowstone

#### Monitoring Sensors
- Temperature logger (Onset HOBO MX2201)
- Humidity sensor (Vaisala HMT330)
- CO₂ analyzer (Vaisala GMP343)
- Water level logger (Solinst Levelogger Edge)
- Current meter (Hach FH950)

#### Safety Equipment
- Helmet with primary and backup lights
- First aid kit (cave-specific)
- Emergency shelter
- Communication device (radio/satellite phone)
- Emergency beacon

### Sensor Deployment

#### Temperature/Humidity Loggers
1. Place at representative locations
2. Avoid direct airflow and water drips
3. Set logging interval to 10 minutes
4. Record deployment depth and location

#### CO₂ Monitors
1. Position at breathing height
2. Away from obvious CO₂ sources
3. Continuous monitoring during survey
4. Calibrate before each trip

#### Water Level Loggers
1. Secure to stable rock
2. Set to record every 5 minutes
3. Note reference datum
4. Download data after each flood event

## Survey Procedures

### Standard Survey Protocol (Tier 1)

#### Setup
1. Establish survey team (minimum 3 people)
2. Check all equipment
3. Review passage maps
4. Establish communication check-in times

#### Measurements
- Station-to-station distance (±0.05m)
- Azimuth (±0.5°)
- Inclination (±0.5°)
- LRUD (left, right, up, down)
- Passage features
- Water levels (if present)

#### Documentation
- Station names and connections
- Passage dimensions
- Notable features
- Photos at 20m intervals
- Water chemistry samples (if applicable)

### Enhanced Monitoring Protocol (Tier 2)

#### Additional Requirements
- Sensor specialist in team
- Continuous CO₂ monitoring
- Water level monitoring
- Reduced measurement interval (2m)

#### Documentation
- All Tier 1 documentation
- Continuous sensor data
- Photogrammetry at key points
- Rock samples (if safe)
- Team observations

### CDZ Active Protocol (Tier 3)

#### Requirements
- Minimum 5-person team
- Safety officer designated
- Continuous monitoring of all parameters
- Evacuation route marked
- Surface communication link

#### Documentation
- Real-time data transmission
- Video recording
- Measurements every 0.5m
- Every point photographed
- Detailed morphology sketches

## Data Collection

### V (Vertical Passage) Measurements

#### Method
1. Measure ceiling height using laser distometer
2. Correct for inclination: `V = h × cos(θ)`
3. Record multiple measurements (±0.05m precision)
4. Note ceiling features and stability

#### Field Form
```

Station: _______
Height: ______ m
Inclination: ______°
Corrected V: ______ m
Notes: ________________

```

### L (Lateral Conduit) Measurements

#### Method
1. Measure maximum and minimum width
2. Calculate average: `L = (w_max + w_min) / 2`
3. Note water level at time of measurement
4. Record discharge if measurable

#### Field Form
```

Station: _______
Max width: ______ m
Min width: ______ m
Average L: ______ m
Water level: ______ m
Discharge: ______ m³/s

```

### F (Flowstone) Measurements

#### Method
1. Use ultrasonic thickness gauge
2. Measure at 3 points, take average
3. Note deposition rate if calculable
4. Photograph with scale

#### Field Form
```

Station: _______
Measurement 1: ______ mm
Measurement 2: ______ mm
Measurement 3: ______ mm
Average F: ______ mm
Deposition rate: ______ mm/yr

```

### Water Chemistry

#### Sample Collection
1. Rinse bottle 3 times with sample water
2. Fill completely, no air bubbles
3. Measure temperature immediately
4. Analyze within 24 hours

#### Field Measurements
- pH (±0.1)
- Temperature (±0.1°C)
- Conductivity (±1 μS/cm)
- Alkalinity (titration)

## Safety Protocols

### General Safety Rules
1. Never survey alone
2. Maintain communication
3. Monitor air quality continuously
4. Know exit route at all times
5. Check weather forecast
6. Carry emergency supplies

### CO₂ Safety

#### Monitoring
- Continuous monitoring in all passages
- Record baseline before entering
- Note changes with depth/activity

#### Action Levels
| CO₂ (ppm) | Action |
|-----------|--------|
| <1000 | Normal operations |
| 1000-2000 | Increased monitoring |
| 2000-5000 | Enhanced protocol, limit time |
| 5000-8500 | Evacuate immediately |
| >8500 | Emergency - rescue required |

### Flood Safety

#### Pre-Survey
- Check weather forecast
- Know catchment area
- Establish flood markers
- Plan evacuation routes

#### During Survey
- Monitor water level continuously
- Note rate of change
- Listen for unusual sounds
- Watch for turbidity increase

#### Evacuation Triggers
- Water level rise >0.5 m/hour
- Discharge >5.0 m³/s
- Visible debris in water
- Sudden water color change

### Structural Safety

#### Warning Signs
- Cracking sounds
- Fresh rockfall
- Visible ceiling cracks
- Water seeping from new locations
- Dust falling from ceiling

#### Response
1. Stop and assess
2. Retreat to safe location
3. Mark dangerous area
4. Report to leadership
5. Do not re-enter without assessment

## Emergency Procedures

### Medical Emergency
1. Assess situation (DANGER - RESPONDER - VICTIM)
2. Call for help (pre-arranged signal)
3. Provide first aid
4. Evacuate if safe
5. Contact emergency services

### Lost Person
1. Stop all other activities
2. Last known location
3. Search protocol activation
4. Communication check
5. Surface contact

### Flood Event
1. Immediate move to high ground
2. Deploy emergency beacon
3. Maintain communication
4. Wait for rescue
5. Do not attempt to swim

### CO₂ Event
1. Don respirator if available
2. Move to lower CO₂ area
3. Assist affected team members
4. Evacuate immediately
5. Report incident

## Data Validation

### In-Field Checks
- Loop closure <0.5% of length
- Measurement precision within limits
- Sensor calibration verified
- Photo documentation complete
- Notes legible and complete

### Post-Survey Validation
1. Download all sensor data
2. Check for gaps or errors
3. Calculate closure errors
4. Compare with previous surveys
5. Flag anomalies for review

### Quality Flags
- **A**: High quality, within limits
- **B**: Acceptable, minor issues
- **C**: Questionable, use with caution
- **D**: Invalid, do not use

## Troubleshooting

### Common Issues

#### Equipment Malfunction
| Issue | Solution |
|-------|----------|
| Laser not working | Check batteries, clean lens |
| Compass stuck | Remove metal objects, re-calibrate |
| Sensor no data | Check connections, restart logger |
| GPS no signal | Move to open area, wait |

#### Data Quality Issues
| Issue | Solution |
|-------|----------|
| Large closure error | Re-survey loop |
| Inconsistent measurements | Repeat measurement |
| Missing data | Check logger settings |
| Sensor drift | Re-calibrate |

#### Safety Concerns
| Issue | Action |
|-------|--------|
| Rising water | Evacuate immediately |
| High CO₂ | Move to ventilated area |
| Unstable ceiling | Mark and avoid |
| Lost team member | Initiate search protocol |

### Emergency Contacts

- **Cave Rescue**: [Local number]
- **Expedition Leader**: [Name, contact]
- **Base Camp**: [Contact info]
- **Emergency Services**: 112 (EU), 911 (US)

## Forms

### Daily Survey Log
```

Date: _______________
Team Leader: _______________
Team Members: _______________
Entry Time: _______________
Exit Time: _______________

Equipment Check:
□ Laser distometer
□ Tape measure
□ Compass/clinometer
□ CO₂ monitor
□ Water level logger
□ Communication device
□ First aid kit

Weather: _______________
Surface Conditions: _______________

Passages Surveyed:

1. ---
2. ---
3. ---

Total Distance: _______________ m
New Stations: _______________

Incidents: _______________
Notes: _______________

Signature: _______________

```

### Incident Report
```

Date: _______________
Time: _______________
Location: _______________
Personnel Involved: _______________

Incident Type:
□ Medical
□ Equipment failure
□ Environmental
□ Other

Description:

---

Actions Taken:

---

Outcome:

---

Witnesses:

---

Report Filed By: _______________

```

---

**Remember**: Safety first, data second. No cave is worth a life.

*Version 1.0 - December 2025*
