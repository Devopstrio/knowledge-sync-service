from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, List, Optional

from src.cdc.event_receiver import CDCEventReceiver
from src.delta.hash_calculator import DocumentDeltaCalculator
from src.invalidation.vector_tombstone import VectorTombstoneManager
from src.sync.incremental_sync import RealtimeIncrementalSyncEngine
from src.config import config

app = FastAPI(
    title="Knowledge Sync Service REST API Server",
    description="Enterprise CDC Pipeline, Webhook Synchronization & Vector DB Delta Invalidation Control Plane",
    version="1.0.0"
)

event_receiver = CDCEventReceiver()
delta_calculator = DocumentDeltaCalculator()
tombstone_manager = VectorTombstoneManager()
sync_engine = RealtimeIncrementalSyncEngine()


class HealthResponse(BaseModel):
    status: str
    service: str
    kafka_topic: str
    batch_invalidation_size: int
    event_types: List[str]


class CDCEventPayload(BaseModel):
    source: str = Field(..., example="confluence")
    event_type: str = Field(..., example="UPDATE")
    doc_id: str = Field(..., example="doc-page-991")
    payload: str = Field(..., example="Updated cloud security architecture document text.")
    previous_hash: Optional[str] = Field("", example="a1b2c3d4e5f6")


class VectorInvalidatePayload(BaseModel):
    collection_name: str = Field(..., example="enterprise-knowledge-base")
    doc_id: str = Field(..., example="doc-page-991")
    soft_delete: Optional[bool] = Field(True, example=True)


@app.get("/healthz", response_model=HealthResponse)
def health_check():
    return HealthResponse(
        status="healthy",
        service=config.app_name,
        kafka_topic=config.kafka_topic,
        batch_invalidation_size=config.batch_invalidation_size,
        event_types=config.supported_event_types
    )


@app.post("/v1/sync/cdc-webhook")
def receive_cdc_webhook(request: CDCEventPayload):
    """
    Receives incoming webhook/CDC events, calculates SHA256 delta hashes, and triggers incremental re-indexing.
    """
    proc = event_receiver.process_incoming_event(
        source=request.source,
        event_type=request.event_type,
        doc_id=request.doc_id,
        payload=request.payload
    )
    if proc.get("status") == "ERROR":
        raise HTTPException(status_code=400, detail=proc["reason"])

    delta = delta_calculator.calculate_delta_fingerprint(
        doc_id=request.doc_id,
        new_content=request.payload,
        existing_hash=request.previous_hash or ""
    )

    sync_result = sync_engine.sync_document_delta(
        doc_id=request.doc_id,
        source=request.source,
        content=request.payload,
        previous_hash=request.previous_hash or ""
    )

    return {
        "event_meta": proc,
        "delta_meta": delta,
        "sync_result": sync_result
    }


@app.post("/v1/sync/invalidate-vector")
def invalidate_vector_tombstone(request: VectorInvalidatePayload):
    """
    Purges or soft-deletes obsolete document vectors in Qdrant/OpenSearch.
    """
    return tombstone_manager.apply_vector_tombstone(
        collection_name=request.collection_name,
        doc_id=request.doc_id,
        soft_delete=request.soft_delete if request.soft_delete is not None else True
    )
