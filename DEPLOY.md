# CAVORA Deployment Guide

## Deployment Options

CAVORA can be deployed in several ways depending on your needs:

1. **Local Installation** - For individual users
2. **Docker Container** - For consistent deployment
3. **Cloud Service** - For team access
4. **Field Deployment** - For offline survey use

---

## 1. Local Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager
- Git (optional)

### Installation Steps

```bash
# Install from PyPI
pip install cavora

# Or install from source
git clone https://gitlab.com/gitdeeper4/cavova.git
cd cavova
pip install -e .

# Verify installation
python -c "import cavora; print(cavora.__version__)"
```

Configuration

Create a configuration file ~/.cavora/config.yaml:

```yaml
# CAVORA Configuration

data:
  directory: "~/cavora-data"
  cache_size: 1000

logging:
  level: "INFO"
  file: "~/cavora-logs/cavora.log"

visualization:
  theme: "dark"
  dashboard_port: 8050

models:
  default_parameters:
    mu_v: 0.15
    mu_l: 0.10
    mu_f: 0.05
    k_vf: 0.23
    k_lf: -0.18
    k_fv: 0.31
    k_fl: -0.25
```

---

2. Docker Deployment

Using Docker Compose (Recommended)

```bash
# Clone repository
git clone https://gitlab.com/gitdeeper4/cavova.git
cd cavova

# Start services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f
```

Using Docker directly

```bash
# Pull image
docker pull gitdeeper4/cavora:latest

# Run container
docker run -d \
  --name cavora \
  -p 8050:8050 \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/output:/app/output \
  -v $(pwd)/config:/app/config \
  gitdeeper4/cavora:latest

# Execute commands
docker exec -it cavora python -m cavora.scripts.generate_report
```

Docker Environment Variables

Variable Description Default
CAVORA_ENV Environment (production/development) production
CAVORA_DATA_DIR Data directory /app/data
CAVORA_LOG_LEVEL Logging level INFO
CAVORA_DB_HOST Database host localhost
CAVORA_DB_PORT Database port 5432
CAVORA_REDIS_HOST Redis host localhost
CAVORA_REDIS_PORT Redis port 6379

---

3. Cloud Deployment

AWS Deployment

```bash
# Using AWS ECS
aws ecs create-cluster --cluster-name cavora

# Create task definition
aws ecs register-task-definition --cli-input-json file://aws-task.json

# Run service
aws ecs create-service \
  --cluster cavora \
  --service-name cavora-web \
  --task-definition cavora:1 \
  --desired-count 2
```

Example aws-task.json:

```json
{
  "family": "cavora",
  "containerDefinitions": [{
    "name": "cavora",
    "image": "gitdeeper4/cavora:latest",
    "memory": 1024,
    "cpu": 512,
    "essential": true,
    "portMappings": [{
      "containerPort": 8050,
      "hostPort": 8050
    }],
    "environment": [{
      "name": "CAVORA_ENV",
      "value": "production"
    }]
  }]
}
```

Google Cloud Platform

```bash
# Deploy to Cloud Run
gcloud builds submit --tag gcr.io/PROJECT-ID/cavora
gcloud run deploy cavora \
  --image gcr.io/PROJECT-ID/cavora \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

Azure Deployment

```bash
# Create container registry
az acr create --resource-group myGroup --name cavoraRegistry --sku Basic

# Build and push
az acr build --registry cavoraRegistry --image cavora:latest .

# Deploy to container instances
az container create \
  --resource-group myGroup \
  --name cavora \
  --image cavoraRegistry.azurecr.io/cavora:latest \
  --dns-name-label cavora-app \
  --ports 8050
```

---

4. Field Deployment (Offline)

Setup on Field Laptop

```bash
# Install on field laptop (no internet)
# 1. Download wheel on internet-connected machine
pip download cavora -d ./offline-packages

# 2. Copy to field laptop
# 3. Install offline
pip install --no-index --find-links ./offline-packages cavora
```

Field Configuration

```yaml
# field-config.yaml
mode: "offline"
data_sync:
  enabled: true
  sync_interval: 3600  # seconds
  backup_on_exit: true

sensors:
  auto_detect: true
  sampling_rate: 0.1  # Hz
  buffer_size: 10000

emergency:
  alert_on_critical: true
  auto_evacuation: true
  backup_contact: "radio@base"
```

Running Offline

```bash
# Start offline monitoring
cavora-field --config field-config.yaml --offline

# Sync data when back online
cavora-sync --upload data/ --server https://api.cavora.org
```

---

5. Database Setup

PostgreSQL

```sql
-- Create database
CREATE DATABASE cavora;
CREATE USER cavora WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE cavora TO cavora;

-- Initialize schema
psql -U cavora -d cavora -f schema.sql
```

TimescaleDB (for time series)

```sql
-- Create hypertable for sensor data
CREATE TABLE sensor_data (
  time TIMESTAMPTZ NOT NULL,
  sensor_id TEXT NOT NULL,
  value DOUBLE PRECISION,
  quality DOUBLE PRECISION
);

SELECT create_hypertable('sensor_data', 'time');
```

Redis (for caching)

```bash
# Start Redis
redis-server --port 6379

# Configure in CAVORA
export CAVORA_REDIS_URL="redis://localhost:6379/0"
```

---

6. Monitoring & Maintenance

Health Checks

```bash
# Check service health
curl http://localhost:8050/health

# Response should be:
{"status": "healthy", "version": "1.0.0", "timestamp": "2025-12-15T10:30:00Z"}
```

Logging

```bash
# View logs
docker logs cavora

# Follow logs
docker logs -f cavora

# Access log file
cat /var/log/cavora/cavora.log
```

Backup

```bash
# Backup data
cavora-backup --output backup-20251215.tar.gz

# Restore data
cavora-restore --input backup-20251215.tar.gz

# Automated backup (cron)
0 2 * * * /usr/local/bin/cavora-backup --output /backups/$(date +\%Y\%m\%d).tar.gz
```

Updates

```bash
# Update via pip
pip install --upgrade cavora

# Update Docker image
docker pull gitdeeper4/cavora:latest
docker-compose up -d

# Database migrations
cavora-migrate --version 1.0.0
```

---

7. Security Considerations

SSL/TLS Configuration

```nginx
# nginx configuration
server {
    listen 443 ssl;
    server_name cavora.example.com;
    
    ssl_certificate /etc/ssl/certs/cavora.crt;
    ssl_certificate_key /etc/ssl/private/cavora.key;
    
    location / {
        proxy_pass http://localhost:8050;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

Authentication

```yaml
# auth-config.yaml
auth:
  enabled: true
  method: "jwt"
  jwt_secret: "your-secret-key"
  token_expiry: 86400  # 24 hours
  
users:
  - username: "surveyor1"
    role: "field"
  - username: "admin"
    role: "admin"
```

Firewall Rules

```bash
# Allow only necessary ports
ufw allow 22/tcp        # SSH
ufw allow 443/tcp       # HTTPS
ufw allow 8050/tcp      # Dashboard
ufw deny from any to any
ufw enable
```

---

8. Troubleshooting

Common Issues

Issue Solution
Docker won't start Check Docker daemon: systemctl status docker
Database connection failed Verify credentials in config
No sensor data Check sensor connections and sampling rate
High memory usage Reduce cache size in config
Dashboard not loading Check port 8050 is accessible

Debug Mode

```bash
# Run in debug mode
cavora --debug

# With Docker
docker run -e CAVORA_ENV=development -p 8050:8050 cavora

# Get system info
cavora-info --verbose
```

Support

· Documentation: https://cavora-lab.netlify.app
· Issues: https://gitlab.com/gitdeeper4/cavova/-/issues
· Email: support@cavora.org

---

9. Performance Tuning

Production Settings

```yaml
# production.yaml
performance:
  workers: 4
  thread_pool: 8
  cache_size: 5000
  database_pool: 10
  
optimization:
  use_numba: true
  parallel_processing: true
  batch_size: 1000
  
resources:
  max_memory: "4GB"
  max_cpu: 2.0
```

Scaling

```bash
# Horizontal scaling with Docker Swarm
docker swarm init
docker stack deploy -c docker-compose.yml cavora

# Scale web service
docker service scale cavora_web=3
```

---

Version Information

· Current Version: 1.0.0
· Last Updated: December 2025
· Compatible Python: 3.8+

---

For additional help, contact deployment@cavora.org
