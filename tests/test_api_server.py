from fastapi.testclient import TestClient
from src.api.server import app

client = TestClient(app)

def test_healthz():
    res = client.get("/healthz")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert "CREATE" in data["event_types"]

def test_cdc_webhook():
    payload = {
        "source": "confluence",
        "event_type": "UPDATE",
        "doc_id": "doc-99",
        "payload": "Updated content text",
        "previous_hash": "oldhash"
    }
    res = client.post("/v1/sync/cdc-webhook", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["sync_result"]["sync_status"] == "SUCCESSFULLY_SYNCHRONIZED"

def test_invalidate_vector():
    payload = {
        "collection_name": "knowledge-base",
        "doc_id": "doc-99",
        "soft_delete": True
    }
    res = client.post("/v1/sync/invalidate-vector", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "VECTOR_INVALIDATED"
