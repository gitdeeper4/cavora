# Installation Guide

## 📋 System Requirements

### Minimum Requirements
- **Python**: 3.8 or higher
- **RAM**: 4GB
- **Storage**: 2GB free space
- **OS**: Linux, macOS, Windows (WSL2 recommended)

### Recommended for Field Deployment
- **Python**: 3.10+
- **RAM**: 8GB
- **Storage**: 10GB SSD
- **OS**: Ubuntu 22.04 LTS or Debian 12
- **Optional**: GPU for ML acceleration (NVIDIA CUDA 11+)

---

## 🚀 Installation Methods

### Method 1: Install from PyPI (Recommended)

```bash
# Basic installation
pip install cavora

# With visualization support
pip install cavora[plot]

# With all features (ML, geospatial, visualization)
pip install cavora[all]

# Specific version
pip install cavora==1.0.0
```

Method 2: Install from Source

```bash
# Clone repository
git clone https://gitlab.com/gitdeeper4/cavova.git
cd cavova

# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .

# Or install normally
pip install .
```

Method 3: Using Docker

```bash
# Pull from Docker Hub
docker pull cavora/field-analysis:1.0.0

# Run container
docker run -it --rm \
  -v $(pwd)/data:/app/data \
  -p 8888:8888 \
  cavora/field-analysis:1.0.0
```

Method 4: Conda Installation

```bash
# Create conda environment
conda create -n cavora python=3.10
conda activate cavora

# Install from conda-forge (if available)
conda install -c conda-forge cavora

# Or install with pip
pip install cavora
```

---

📦 Dependencies

Core Dependencies

```
numpy>=1.19.0      # Numerical computations
scipy>=1.5.0       # Scientific algorithms
pandas>=1.1.0      # Data manipulation
matplotlib>=3.3.0  # Basic plotting
```

Optional Dependencies

Visualization & Dashboard

```
plotly>=5.0.0      # Interactive plots
dash>=2.0.0        # Web dashboard
```

Geospatial Analysis

```
geopandas>=0.10.0  # Spatial data
shapely>=1.8.0     # Geometric operations
rasterio>=1.2.0    # Raster data
```

Machine Learning

```
scikit-learn>=0.23.0  # ML algorithms
tensorflow>=2.0.0     # Deep learning (optional)
torch>=1.9.0          # PyTorch (optional)
```

Field Data Processing

```
pyserial>=3.5      # Sensor communication
obspy>=1.2.0       # Seismic data
netCDF4>=1.5.0     # Climate data
```

---

🔧 Platform-Specific Instructions

Linux (Ubuntu/Debian)

```bash
# Update package manager
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install -y python3 python3-pip python3-venv

# Install system dependencies
sudo apt install -y gdal-bin libgdal-dev libgeos-dev
sudo apt install -y libhdf5-dev libnetcdf-dev

# Install Cavora
pip install cavora[all]
```

macOS

```bash
# Install Homebrew if not present
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.10

# Install GDAL
brew install gdal geos

# Install Cavora
pip install cavora[all]
```

Windows (WSL2 - Recommended)

```powershell
# In PowerShell as Administrator
wsl --install -d Ubuntu

# In WSL2 Ubuntu terminal
sudo apt update
sudo apt install -y python3-pip python3-venv
pip install cavora[all]
```

Windows (Native)

```cmd
# Download Python 3.10+ from python.org
# Install with "Add to PATH" option

# Open Command Prompt as Administrator
pip install --upgrade pip
pip install cavora[all]

# For GDAL, use pre-built wheels
pip install gdal‑3.4.1‑cp310‑cp310‑win_amd64.whl
```

---

🧪 Verify Installation

```bash
# Check version
python -c "import cavora; print(cavora.__version__)"
# Expected: 1.0.0

# Run basic test
python -c "
from cavora.core import van_der_pol
print('Van der Pol oscillator:', van_der_pol.__doc__[:50])
"

# Run full test suite (if installed from source)
pytest tests/ -v
```

---

📱 Mobile/Field Device Installation

Android (Termux)

```bash
# Install Termux from F-Droid
# Open Termux and run:

pkg update && pkg upgrade
pkg install python python-pip
pip install cavora[field]

# For sensor connectivity
pkg install android-tools
termux-setup-storage
```

Raspberry Pi

```bash
# Raspberry Pi OS (64-bit recommended)
sudo apt update
sudo apt install -y python3-pip python3-venv
sudo apt install -y libatlas-base-dev libhdf5-dev

pip install cavora[field]
```

---

🐳 Docker Deep Dive

Dockerfile

```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gdal-bin \
    libgdal-dev \
    libgeos-dev \
    libhdf5-dev \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Install Cavora
RUN pip install -e .

# Expose port
EXPOSE 8888

# Run command
CMD ["python", "-m", "cavora.api"]
```

Docker Compose

```yaml
# docker-compose.yml
version: '3.8'

services:
  cavora:
    build: .
    ports:
      - "8888:8888"
    volumes:
      - ./data:/app/data
      - ./models:/app/models
      - ./logs:/app/logs
    environment:
      - CAVORA_ENV=development
      - CAVORA_DEBUG=true
    restart: unless-stopped

  postgres:
    image: postgres:15
    environment:
      - POSTGRES_DB=cavora
      - POSTGRES_USER=cavora
      - POSTGRES_PASSWORD=cavora123
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    volumes:
      - grafana_data:/var/lib/grafana

volumes:
  postgres_data:
  grafana_data:
```

---

⚙️ Configuration

Environment Variables

```bash
# Create .env file
cat > .env << EOF
CAVORA_ENV=production
CAVORA_DEBUG=false
CAVORA_DATA_DIR=./data
CAVORA_MODELS_DIR=./models
CAVORA_LOG_DIR=./logs
CAVORA_LOG_LEVEL=INFO
