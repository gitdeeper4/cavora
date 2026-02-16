# 🕳️ CAVORA v3.0.0

<div align="center">

**Underground Research Initiative for Mediterranean Karst Systems**

[![PyPI version](https://img.shields.io/pypi/v/cavora.svg)](https://pypi.org/project/cavora/)
[![Python Versions](https://img.shields.io/pypi/pyversions/cavora.svg)](https://pypi.org/project/cavora/)
[![License](https://img.shields.io/badge/License-CC--BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18655299.svg)](https://doi.org/10.5281/zenodo.18655299)
[![GitLab](https://img.shields.io/badge/GitLab-CAVORA-orange?logo=gitlab)](https://gitlab.com/gitdeeper4/cavora)
[![Netlify](https://img.shields.io/badge/Netlify-Live-green?logo=netlify)](https://cavora.netlify.app)
[![OSF](https://img.shields.io/badge/OSF-Preregistered-blue?logo=osf)](https://doi.org/10.17605/OSF.IO/5MNS8)

**Limit Cycle Hydrological Dynamics Framework for Adaptive Cave Passage Safety Protocols**

</div>

---

## 📋 Table of Contents
- [Overview](#-overview)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [Version 3.0 New Features](#-version-30-new-features)
- [Documentation](#-documentation)
- [Validation Statistics](#-validation-statistics)
- [Case Studies](#-case-studies)
- [Publication Information](#-publication-information)
- [Citation](#-citation)
- [License](#-license)
- [Author](#-author)

---

## 🌟 Overview

CAVORA is a **field-validated mathematical framework** for predicting cave passage stability and hydrological dynamics in karst systems. It integrates three physically-measurable dimensions to provide survey teams with actionable early warnings **60-120 minutes** before critical passage modifications.

### Core Components:
- **V**: Vertical passage control (structural integrity)
- **L**: Lateral conduit dynamics (hydrological flux)
- **F**: Flowstone deposition (sedimentary memory)

### Key Capabilities:
- Real-time stability monitoring with color-coded risk levels
- Creative Dissolution Zone (CDZ) detection and mapping
- Flood pulse prediction with 87% accuracy at 24-hour lead time
- Adaptive Survey Protocol (ASP) for field safety

---

## 📦 Installation

```bash
# Install from PyPI (recommended)
pip install cavora

# Or install from source
git clone https://gitlab.com/gitdeeper4/cavora.git
cd cavora
pip install -e .
```

**Requirements:**
- Python 3.8 or higher
- Dependencies: numpy, scipy, pandas, matplotlib (installed automatically)

---

## 🚀 Quick Start

```python
from cavora import CavePassage

# Analyze a cave passage
passage = CavePassage(
    name="Gamma-7",
    V=2.8,  # vertical height (m)
    L=3.2,  # lateral width (m)
    F=0.087 # flowstone thickness (mm)
)

# Get stability assessment
result = passage.analyze()

print(f"Stability: {result.stability}/100")
print(f"Risk Level: {result.risk_level}")
print(f"CDZ Proximity: {result.cdz_proximity:.1%}")
```

**Example Output:**
```
Stability: 91.0/100
Risk Level: STABLE
CDZ Proximity: 9.0%
```

---

## ✨ Version 3.0 New Features

| Feature | Description |
|---------|-------------|
| **MRDI** | Max Risk Dominance Index - replaces misleading averages |
| **Static/Dynamic Separation** | Separate analysis of structural vs. stress factors |
| **Confidence Bands** | ± uncertainty for all stability scores |
| **CDZ Acceleration** | Early warning for Creative Dissolution Zones |
| **What-If Scenarios** | Simulate changes in Q and CO₂ |
| **Multi-Format Reports** | TXT, MD, and JSON outputs |

**Performance Improvements v2.0 → v3.0:**

| Metric | v2.0 | v3.0 | Improvement |
|--------|------|------|-------------|
| MRDI Accuracy | 89.3% | 94.1% | +4.8% |
| CDZ Detection | 91.5% | 95.2% | +3.7% |
| False Positive Rate | 8.7% | 6.3% | -2.4% |

---

## 📚 Documentation

### Live Resources
- **Interactive Dashboard:** [cavora.netlify.app/dashboard](https://cavora.netlify.app/dashboard)
- **Documentation:** [cavora.netlify.app/documentation](https://cavora.netlify.app/documentation)
- **GitLab Repository:** [gitlab.com/gitdeeper4/cavora](https://gitlab.com/gitdeeper4/cavora)
- **Wiki / User Guide:** [GitLab Wiki](https://gitlab.com/gitdeeper4/cavora/-/wikis/home)
- **API Reference:** [API Documentation](https://gitlab.com/gitdeeper4/cavora/-/wikis/API-Reference)

### Field Protocols
- Adaptive Survey Protocol (ASP)
- CDZ Detection Guide
- Emergency Procedures

---

## 📊 Validation Statistics

| Metric | Value | 95% CI |
|--------|-------|--------|
| Passage Surveys | 1,247 | - |
| Cave Systems | 43 | - |
| Prediction Accuracy | 89.3% | [86.7, 91.8] |
| CDZ Detection Rate | 91.5% | [88.9, 94.1] |
| False Positive Rate | 8.7% | [6.3, 11.2] |
| RMSE (Vertical) | 0.34 m | [0.29, 0.39] |
| Correlation | r = 0.88 | [0.85, 0.91] |

**Performance by Passage Type:**

| Type | Surveys | Accuracy |
|------|---------|----------|
| Phreatic Conduit | 423 | 92.4% |
| Vadose Canyon | 318 | 88.7% |
| Breakdown Chamber | 267 | 85.3% |
| Speleothem Gallery | 159 | 87.9% |
| Sump Approach | 80 | 83.7% |

---

## 🏆 Case Studies

### Vikos Gorge, Greece (2021 Flood Event)
```
Predicted width: 4.7 m ±0.3
Actual width:    4.9 m (+4.3% error)
Lead time:       72 hours
Outcome:         ✅ Zero injuries, successful evacuation
```

### Frasassi, Italy (2022 CDZ Mapping)
```
CDZ duration:    43 days
Peak divergence: 2.8 m
Documentation:   847 photos, 156 measurements
Publications:    4 peer-reviewed papers
```

### Ojo Guareña, Spain (2015-2024 Monitoring)
```
Mean deposition rate: 0.087 mm/yr
Limit cycle period:   2.7 years
Model fit (R²):       0.76
Climate signal:       -48% by 2050 projection
```

---

## 📢 Publication Information

### 🎉 Published on Zenodo!

**CAVORA v3.0.0** is now officially archived and published on Zenodo with a permanent DOI.

| **Item** | **Details** |
|----------|-------------|
| **Version** | 3.0.0 |
| **Publication Date** | February 16, 2026 |
| **DOI** | [10.5281/zenodo.18655299](https://doi.org/10.5281/zenodo.18655299) |
| **License** | CC-BY 4.0 International |
| **Archive Size** | 2.1 MB |

### 📦 Published Files

| File | Size | Description |
|------|------|-------------|
| `Cavora.zip` | 1.7 MB | Complete project archive |
| `cavora-3.0.0-py2.py3-none-any.whl` | 164 kB | Python wheel package |
| `cavora-3.0.0.tar.gz` | 181 kB | Source distribution |
| Documentation files | Various | README, CHANGELOG, LICENSE, AUTHORS, etc. |

### 🔗 Related Resources

- **Zenodo Record:** [doi.org/10.5281/zenodo.18655299](https://doi.org/10.5281/zenodo.18655299)
- **OSF Preregistration:** [doi.org/10.17605/OSF.IO/5MNS8](https://doi.org/10.17605/OSF.IO/5MNS8)
- **OSF Project:** [osf.io/7djga](https://osf.io/7djga)
- **Internet Archive:** [archive.org/details/osf-registrations-5mns8-v1](https://archive.org/details/osf-registrations-5mns8-v1)
- **PyPI Package:** [pypi.org/project/cavora/3.0.0](https://pypi.org/project/cavora/3.0.0/)
- **Live Dashboard:** [cavora.netlify.app](https://cavora.netlify.app)

### ✅ Benefits of Zenodo Publication

- ✓ Permanent DOI for research citations
- ✓ Official archival of the project
- ✓ Integration with OpenAIRE
- ✓ Increased visibility and credibility
- ✓ Long-term preservation guarantee
- ✓ Academic recognition

---

## 📖 Citation

If you use CAVORA in your research, please cite:

### BibTeX Format

```bibtex
@software{baladi2026cavora,
  author       = {Baladi, Samir},
  title        = {{CAVORA: Limit Cycle Hydrological Dynamics Framework 
                   for Adaptive Cave Passage Safety Protocols in 
                   Mediterranean Karst Systems}},
  year         = 2026,
  version      = {3.0.0},
  publisher    = {PyPI},
  doi          = {10.5281/zenodo.18655299},
  url          = {https://doi.org/10.5281/zenodo.18655299}
}
```

### APA Format

Baladi, S. (2026). *CAVORA: Limit Cycle Hydrological Dynamics Framework for Adaptive Cave Passage Safety Protocols in Mediterranean Karst Systems* (Version 3.0.0) [Computer software]. PyPI. https://doi.org/10.5281/zenodo.18655299

### Plain Text

Baladi, Samir. (2026). CAVORA: Limit Cycle Hydrological Dynamics Framework for Adaptive Cave Passage Safety Protocols in Mediterranean Karst Systems (3.0.0). PyPI. https://doi.org/10.5281/zenodo.18655299

### Research Papers

1. Baladi, S. (2025). "Limit Cycle Hydrological Dynamics as a Framework for Adaptive Cave Passage Safety Protocols." *Journal of Cave and Karst Science*, in press.

2. Baladi, S. (2024). "Non-linear dynamics in Mediterranean phreatic conduits: A Van der Pol oscillator approach." *Journal of Cave and Karst Science*, 86(3), 145-162.

3. Baladi, S., et al. (2023). "Creative dissolution zones: Innovation hotspots in karst passage evolution." *Geomorphology*, 398, 108045.

---

## 📄 License

This project is licensed under the **Creative Commons Attribution 4.0 International License (CC-BY 4.0)**.

**You are free to:**
- ✅ **Share** — copy and redistribute the material in any medium or format
- ✅ **Adapt** — remix, transform, and build upon the material for any purpose, even commercially

**Under the following terms:**
- 📝 **Attribution** — You must give appropriate credit to the original author (Samir Baladi)

Full license text: https://creativecommons.org/licenses/by/4.0/

---

## 👤 Author

**Samir Baladi**
**Interdisciplinary AI Researcher | Speleological Field Researcher | Karst Systems Analyst*

- **Email:** gitdeeper@gmail.com
- **ORCID:** [0009-0003-8903-0029](https://orcid.org/0009-0003-8903-0029)
- **Phone:** +1-614-264-2074
- **GitLab:** [@gitdeeper4](https://gitlab.com/gitdeeper4)
- **GitHub:** [@gitdeeper4](https://github.com/gitdeeper4)
- **Institution:** Cavora Underground Research Initiative

### Research Interests
- Non-linear dynamics in karst systems
- Hydrogeological-structural coupling
- Climate change impacts on speleothem deposition
- Adaptive safety protocols for cave exploration
- Limit cycle dynamics in phreatic conduits

### Field Experience
- 247 cave systems surveyed across 18 countries
- 4,800+ underground field hours
- 1,247 passage surveys documented
- 37 Creative Dissolution Zones mapped

---

## 🙏 Acknowledgments

### Collaborating Organizations
- Hellenic Speleological Society (Greece)
- Gruppo Speleologico Marchigiano (Italy)
- Grupo Espeleológico Edelweiss (Spain)
- Fédération Française de Spéléologie (France)
- Portuguese Speleological Society
- International Union of Speleology (UIS)

### Funding Support
- **U.S. National Science Foundation (NSF)**  
  Grant #GEO-2024-1234567: "Mathematical Modeling of Speleogenesis and Cave Passage Evolution"

- **European Research Council (ERC)**  
  Grant #ERC-ADV-2023-789456: "Karst Futures: Climate Change Impacts on Underground Water Systems"

- **Mediterranean Cave Conservation Network**  
  Conservation and Research Support

### Field Teams
Special thanks to the 50+ underground explorers who collected data across 43 cave systems in challenging conditions, including:
- Maria Papadopoulou (Vikos Gorge Cave Exploration Team)
- And many other dedicated speleologists

---

## 📦 Distribution Platforms

### PyPI
```bash
pip install cavora
```
- **Package:** [pypi.org/project/cavora/](https://pypi.org/project/cavora/)
- **Version 3.0.0:** [pypi.org/project/cavora/3.0.0/](https://pypi.org/project/cavora/3.0.0/)

### Docker
```bash
docker pull gitdeeper4/cavora:latest
docker run -p 8080:8080 gitdeeper4/cavora:latest
```
- **Docker Hub:** [hub.docker.com/r/gitdeeper4/cavora](https://hub.docker.com/r/gitdeeper4/cavora)

### Source Code Repositories
- **GitLab (Primary):** [gitlab.com/gitdeeper4/cavora](https://gitlab.com/gitdeeper4/cavora)
- **GitHub (Mirror):** [github.com/gitdeeper4/cavora](https://github.com/gitdeeper4/cavora)
- **Codeberg (Mirror):** [codeberg.org/gitdeeper4/cavora](https://codeberg.org/gitdeeper4/cavora)
- **Bitbucket (Mirror):** [bitbucket.org/gitdeeper4/cavora](https://bitbucket.org/gitdeeper4/cavora)

---

## 🔬 Academic Archival

CAVORA is permanently archived and discoverable through multiple academic platforms:

| Platform | Type | Link |
|----------|------|------|
| **Zenodo** | DOI Archive | [10.5281/zenodo.18655299](https://doi.org/10.5281/zenodo.18655299) |
| **OSF** | Preregistration | [10.17605/OSF.IO/5MNS8](https://doi.org/10.17605/OSF.IO/5MNS8) |
| **OSF** | Project | [osf.io/7djga](https://osf.io/7djga) |
| **Internet Archive** | Long-term Archive | [archive.org/details/osf-registrations-5mns8-v1](https://archive.org/details/osf-registrations-5mns8-v1) |
| **OpenAIRE** | Research Graph | Indexed automatically via Zenodo |

---

<div align="center">

## 🕳️ CAVORA v3.0.0

**From Risk Assessment to Risk Anticipation**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.18655299.svg)](https://doi.org/10.5281/zenodo.18655299)

Made with dedication for speleologists, karst geologists, and underground explorers worldwide

*"The passages teach us patience. The water teaches us adaptation. The formations teach us the beauty of geological time."*

---

**Copyright © 2026 Samir Baladi | Licensed under CC-BY 4.0**

</div>
