<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# Knowledge Sync Service

### Enterprise CDC Pipeline, Webhook Synchronization & Vector DB Delta Invalidation Control Plane

**Change Data Capture (CDC) • SHA256 Delta Hashing • Vector DB Tombstones • Kafka & MSK Streaming** 

[![Knowledge Sync Service](https://img.shields.io/badge/Platform-Knowledge_Sync_Service-7B42F6?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![CDC Events](https://img.shields.io/badge/CDC-Kafka_MSK_Debezium-0A66C2?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Infrastructure](https://img.shields.io/badge/IaC-Terraform_MSK_EKS-623CE4?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)
[![Consistency](https://img.shields.io/badge/Consistency-Sub--120ms_Eventual-success?style=for-the-badge&labelColor=000000)](https://devopstrio.co.uk/)

</div>

---

## 🏛️ Strategic Executive Overview & Sync Architecture Vision

**Knowledge Sync Service** is an enterprise Change Data Capture (CDC) and real-time knowledge base synchronization control plane designed to maintain strict eventual consistency between dynamic SaaS data sources and vector search databases (Qdrant, OpenSearch).

When enterprise documents mutate in Confluence, Slack, or databases, outdated vector embeddings lead to severe AI hallucination. This platform resolves vector drift using **Kafka Event Streams**, **Cryptographic SHA256 Delta Hashing**, **Soft-Delete Vector Tombstones**, and **Sub-120ms Incremental Vector Re-Indexing**.

![Knowledge Sync Service Architecture](docs/images/architecture_diagram.jpg)

---

## 🔄 Real-Time Event-Driven Sync Workflow

```mermaid
flowchart TD
    A[SaaS Webhooks / Database CDC Pipelines] -->|1. Transmit Change Event| B[Knowledge Sync REST API]
    
    subgraph CDC Processing Core
        B --> C[Webhook & Kafka Event Receiver]
        B --> D[SHA256 Delta Fingerprint Calculator]
        B --> E[Vector DB Tombstone Manager]
        B --> F[Real-Time Incremental Sync Engine]
        
        C --> G[CDC Events & Change Deltas]
        D --> G
        E --> G
        F --> G
    end

    C --> H[AWS MSK Kafka CDC Event Stream]
    F --> I[Qdrant / OpenSearch Vector Database]
    
    B -->|2. Provision Kafka & Sync Workers| J[Terraform AWS MSK & Sync Worker Fleet Modules]
```

---

## 💎 Core Capabilities & Deep Feature Analysis

### 1. ⚡ Event-Driven CDC Receiver (`src/cdc/`)
* **Real-Time Ingestion**: Consumes webhook notifications and Kafka events for `CREATE`, `UPDATE`, `DELETE`, and `HARD_TOMBSTONE` lifecycle mutations.

### 2. 🔑 SHA256 Delta Fingerprint Calculator (`src/delta/`)
* **Mutation Detection**: Computes cryptographic content hashes to verify whether text has actually changed before triggering costly embedding re-computation.

### 3. 🪦 Vector DB Tombstone Invalidation (`src/invalidation/`)
* **Zero-Downtime Purging**: Soft-deletes obsolete vector embeddings via payload tombstone flags to immediately exclude stale documents from RAG retrieval.

### 4. 🔄 Real-Time Incremental Sync Engine (`src/sync/`)
* **Sub-120ms Lag**: Orchestrates immediate delta re-indexing to guarantee near real-time eventual consistency.

---

## 📂 Repository Directory & Component Structure

```
knowledge-sync-service/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated CI pipeline
├── docs/
│   ├── ARCHITECTURE.md          # Comprehensive architectural specification
│   ├── deployment-guide.md      # Step-by-step deployment guide
│   └── images/
│       └── architecture_diagram.jpg # High-resolution architecture visual
├── src/
│   ├── config.py                # Service settings & Kafka topics
│   ├── cdc/
│   │   └── event_receiver.py    # Webhook & Kafka CDC event receiver
│   ├── delta/
│   │   └── hash_calculator.py   # SHA256 document delta fingerprint calculator
│   ├── invalidation/
│   │   └── vector_tombstone.py  # Vector DB soft-delete tombstone manager
│   ├── sync/
│   │   └── incremental_sync.py  # Real-time incremental sync engine
│   └── api/
│       └── server.py            # Knowledge Sync FastAPI Gateway
├── terraform/
│   ├── kafka_event_stream/
│   │   ├── main.tf              # AWS MSK Kafka Event Stream module
│   │   ├── variables.tf         # Module variables
│   │   └── outputs.tf           # Module outputs
│   └── sync_worker_fleet/
│       ├── main.tf              # Auto-scaling EKS sync worker fleet module
│       ├── variables.tf         # Module variables
│       └── outputs.tf           # Module outputs
├── tests/
│   ├── test_event_receiver.py   # Event receiver unit tests
│   ├── test_hash_calculator.py  # Hash calculator unit tests
│   ├── test_vector_tombstone.py # Tombstone manager unit tests
│   ├── test_incremental_sync.py # Incremental sync unit tests
│   └── test_api_server.py       # API server integration tests
├── Dockerfile                   # Production container definition
├── docker-compose.yml           # Container orchestration definition
├── requirements.txt             # Python dependencies
├── pytest.ini                   # Pytest environment config
└── README.md                    # Project documentation
```

---

## 📊 Invalidation Strategy Matrix

| Strategy | Batch Nightly Re-Index | Knowledge Sync Service Platform |
| :--- | :---: | :---: |
| **Consistency Lag** | 24 Hours (High Stale Risk) | ✅ **Sub-120ms Real-Time Eventual** |
| **Delta Detection** | Full Re-Scan | ✅ **Cryptographic SHA256 Hashing** |
| **Vector Invalidation** | Hard Drop | ✅ **Instant Soft-Delete Tombstones** |
| **Compute Overhead** | Massive Batch Overhead | ✅ **Lightweight Delta Re-Indexing** |
| **Streaming Pipeline** | None | ✅ **AWS MSK / Kafka Streaming** |

---

## 🚀 Quick Start & Deployment Guide

### 1. Local Installation

```bash
# Clone repository
git clone https://github.com/Devopstrio/knowledge-sync-service.git
cd knowledge-sync-service

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the Sync Service Gateway

```bash
uvicorn src.api.server:app --host 0.0.0.0 --port 8000
```

### 3. Send CDC Webhook Payload

```bash
curl -X POST "http://localhost:8000/v1/sync/cdc-webhook" \
     -H "Content-Type: application/json" \
     -d '{
       "source": "confluence",
       "event_type": "UPDATE",
       "doc_id": "doc-page-991",
       "payload": "Updated cloud security architecture document text.",
       "previous_hash": "a1b2c3d4e5f6"
     }'
```

### 4. Apply Vector Tombstone Invalidation

```bash
curl -X POST "http://localhost:8000/v1/sync/invalidate-vector" \
     -H "Content-Type: application/json" \
     -d '{
       "collection_name": "enterprise-knowledge-base",
       "doc_id": "doc-page-991",
       "soft_delete": true
     }'
```

### 5. Running Automated Test Suite

```bash
pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
