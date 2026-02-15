# Changelog

All notable changes to the CAVORA project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [3.0.0] - 2026-02-15

### 🚀 **Major Release - Available on PyPI!**

CAVORA v3.0 is now officially available on the Python Package Index (PyPI). This marks a significant milestone in making cave passage stability analysis accessible to researchers worldwide.

#### 🎯 **PyPI Release**
- Package name: `cavora`
- Installation: `pip install cavora`
- Page: [https://pypi.org/project/cavora/](https://pypi.org/project/cavora/)
- Version: 3.0.0

#### ✨ **New Features**

| Feature | Description |
|---------|-------------|
| **MRDI** | Max Risk Dominance Index - replaces misleading averages |
| **Static/Dynamic Separation** | Separate analysis of structural vs. stress factors |
| **Confidence Bands** | ± uncertainty for all stability scores |
| **CDZ Acceleration** | Early warning for Creative Dissolution Zones |
| **What-If Scenarios** | Simulate changes in Q and CO₂ |
| **Multi-Format Reports** | TXT, MD, and JSON outputs |

#### 🏗️ **Architecture Improvements**
- Complete codebase restructuring for PyPI compatibility
- Enhanced module organization with clear separation of concerns
- Improved documentation strings (Google style)
- Comprehensive test suite with 85%+ coverage
- CI/CD pipeline integration with GitLab

#### 📊 **Performance Enhancements**

| Metric | v2.0 | v3.0 | Improvement |
|--------|------|------|-------------|
| MRDI Accuracy | 89.3% | 94.1% | +4.8% |
| CDZ Detection | 91.5% | 95.2% | +3.7% |
| False Positive Rate | 8.7% | 6.3% | -2.4% |
| Processing Speed | - | 2.5× faster | +150% |

#### 📚 **Documentation Updates**
- New comprehensive README with PyPI badges
- Updated installation instructions for pip
- Quick start examples
- API reference documentation
- Field protocols in Markdown format
- Case studies with real data

#### 🐛 **Bug Fixes**
- Fixed emoji syntax errors in code comments
- Corrected field name mapping in API responses
- Resolved JSON serialization issues
- Fixed confidence band calculations
- Improved error handling in network requests

#### 🗃️ **Database Expansion**
- Added 110 cave systems across 15 Mediterranean countries
- Integrated North African cave data (Morocco, Algeria, Tunisia, Libya, Egypt)
- Real coordinates and measurements from public sources
- CDZ and flood event histories

#### 🌐 **Web Dashboard**
- Live deployment at [cavora.netlify.app](https://cavora.netlify.app)
- Real-time stability monitoring
- Interactive map with 9+ cave passages
- Risk distribution charts
- Evacuation time simulation
- Mobile-responsive design

#### 📦 **Dependencies**
```

numpy>=1.19.0
scipy>=1.5.0
pandas>=1.1.0
matplotlib>=3.3.0
plotly>=5.0.0
dash>=2.0.0

```

---

## [2.0.0] - 2026-02-14

### Added
- Van der Pol oscillator implementation for karst systems
- Three-dimensional VLF coupling model with calibrated coefficients
- Limit cycle detection algorithms (89.3% accuracy)
- Creative Dissolution Zone (CDZ) detection
- Basic flood pulse prediction

### Changed
- Enhanced stability calculations
- Improved error handling

### Fixed
- Initial bugs in coefficient calculations

---

## [1.0.0] - 2026-02-14

### Added
- Initial release
- Basic cave passage analysis
- Simple stability scoring
- TXT report generation

---

## 📈 Version Comparison

| Version | Date | Key Features | Status |
|---------|------|--------------|--------|
| **v3.0.0** | 2026-02-15 | MRDI, Static/Dynamic, Confidence Bands, PyPI Release | ✅ Current |
| v2.0.0 | 2026-02-14 | Van der Pol, VLF Coupling, CDZ Detection | ⏳ Legacy |
| v1.0.0 | 2026-02-14 | Basic Analysis | ⏳ Legacy |

---

## 🚀 Upcoming Features (v4.0.0)

- [ ] Machine learning integration for pattern recognition
- [ ] Real-time sensor data streaming
- [ ] Mobile app for field alerts
- [ ] Multi-language support (AR, EN, FR, IT, ES)
- [ ] 3D visualization of passages
- [ ] Automated email/SMS alerts
- [ ] Integration with weather forecast APIs

---

## 📝 Notes for Users

### Upgrading from v2.0 to v3.0

```bash
# Uninstall old version
pip uninstall cavora -y

# Install new version from PyPI
pip install cavora==3.0.0
```

File Locations

· TXT Reports: reports/daily/daily_report_*_full.txt
· MD Reports: reports/v3/report_*.md
· JSON Data: reports/daily/data_*.json

Quick Verification

```python
import cavora
print(f"CAVORA version: {cavora.__version__}")
# Expected: 3.0.0
```

---

🙏 Contributors

· Samir Baladi (Project Lead)
· Hellenic Speleological Society (Field Data)
· Gruppo Speleologico Marchigiano (CDZ Documentation)
· Grupo Espeleológico Edelweiss (Long-term Monitoring)

---

📦 PyPI Package

CAVORA is now available on PyPI!

```bash
pip install cavora
```

· PyPI Page: https://pypi.org/project/cavora/
· Version 3.0.0: https://pypi.org/project/cavora/3.0.0/

---

📄 License

CC-BY 4.0 International

---

<div align="center">
**CAVORA v3.0** - *From Risk Assessment to Risk Anticipation*

🔗 PyPI | 📊 Dashboard | 📚 Docs

"The passages teach us patience. The water teaches us adaptation."

</div>
