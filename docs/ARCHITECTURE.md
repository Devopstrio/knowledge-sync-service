# Knowledge Sync Service Architecture

The **Knowledge Sync Service Control Plane** manages real-time Change Data Capture (CDC), SHA256 document delta fingerprinting, soft-delete vector tombstones, and automated incremental vector DB re-indexing across enterprise SaaS systems and vector databases.

![Knowledge Sync Service Architecture](images/architecture_diagram.jpg)

## System Architecture & Workflow

```mermaid
flowchart TD
    Client[SaaS Webhooks / Database CDC Pipelines] -->|1. Transmit Change Event| API[Knowledge Sync REST API]
    
    subgraph CDC Processing Core
        API --> CDC[Webhook & Kafka Event Receiver]
        API --> Delta[SHA256 Delta Fingerprint Calculator]
        API --> Tombstone[Vector DB Tombstone Manager]
        API --> SyncEngine[Real-Time Incremental Sync Engine]
        
        CDC --> ChangeQueue[CDC Events & Change Deltas]
        Delta --> ChangeQueue
        Tombstone --> ChangeQueue
        SyncEngine --> ChangeQueue
    end

    CDC --> Kafka[AWS MSK Kafka CDC Event Stream]
    SyncEngine --> VectorDB[Qdrant / OpenSearch Vector Database]
    
    API -->|2. Provision Kafka & Sync Workers| IaC[Terraform AWS MSK & Sync Worker Fleet Modules]
```

## Component Breakdown

1. **Knowledge Sync REST API (`src/api/server.py`)**
   - Exposes REST endpoints (`/healthz`, `/v1/sync/cdc-webhook`, `/v1/sync/invalidate-vector`).

2. **CDC Event Receiver (`src/cdc/event_receiver.py`)**
   - Processes real-time webhook calls and Kafka stream events (`CREATE`, `UPDATE`, `DELETE`, `HARD_TOMBSTONE`).

3. **SHA256 Delta Fingerprint Calculator (`src/delta/hash_calculator.py`)**
   - Calculates cryptographic SHA256 content hashes to determine if text content has mutated before triggering vector re-indexing.

4. **Vector DB Tombstone Manager (`src/invalidation/vector_tombstone.py`)**
   - Marks obsolete document chunks with soft-delete tombstones or hard purges in Qdrant and OpenSearch.

5. **Real-Time Incremental Sync Engine (`src/sync/incremental_sync.py`)**
   - Coordinates end-to-end event handling, delta validation, tombstone application, and incremental vector re-indexing under 120ms lag.

6. **Infrastructure IaC (`terraform/`)**
   - `kafka_event_stream/`: AWS MSK Kafka cluster module (`kafka.m5.large`) for high-throughput CDC event streams.
   - `sync_worker_fleet/`: Auto-scaling EKS worker node group (`c6i.xlarge`) for fast hashing and incremental sync execution.
