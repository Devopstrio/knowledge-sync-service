import os
from pydantic import BaseModel, Field
from typing import List

class SyncServiceConfig(BaseModel):
    """
    Central Configuration for Knowledge Sync Service.
    Configures event streams (Kafka/MSK), CDC webhook secrets, and vector invalidation batch sizes.
    """
    app_name: str = Field("Knowledge Sync Service Control Plane", description="Sync Service Application Name")
    environment: str = Field(default_factory=lambda: os.getenv("ENVIRONMENT", "production"))
    debug: bool = Field(default_factory=lambda: os.getenv("DEBUG", "false").lower() == "true")
    
    # CDC & Invalidation Settings
    kafka_topic: str = Field("devopstrio.knowledge.cdc.events", description="Kafka topic for CDC change events")
    batch_invalidation_size: int = Field(100, description="Max batch size for vector tombstone invalidations")
    sync_interval_seconds: int = Field(30, description="Real-time sync polling interval")
    
    # Supported Connectors
    supported_event_types: List[str] = Field(["CREATE", "UPDATE", "DELETE", "HARD_TOMBSTONE"])

config = SyncServiceConfig()
