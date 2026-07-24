# Deployment Guide: Knowledge Sync Service

This guide covers deployment procedures for the Knowledge Sync Service control plane, AWS MSK Kafka stream, and auto-scaling sync worker fleet.

## 1. Local Development Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/knowledge-sync-service.git
cd knowledge-sync-service

# Create Python virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run pytest test suite
python -m pytest -v tests/

# Launch Sync Service API Server
uvicorn src.api.server:app --reload --host 0.0.0.0 --port 8000
```

## 2. Docker Container Deployment

```bash
# Build and run API server stack
docker-compose up -d --build

# Verify server health status
curl http://localhost:8000/healthz
```

## 3. Terraform Kafka Stream & Worker Fleet Provisioning

```bash
# Deploy AWS MSK Kafka CDC Event Stream Cluster
cd terraform/kafka_event_stream
terraform init && terraform apply -auto-approve

# Deploy Auto-Scaling Sync Worker Fleet
cd ../sync_worker_fleet
terraform init && terraform apply -auto-approve
```
