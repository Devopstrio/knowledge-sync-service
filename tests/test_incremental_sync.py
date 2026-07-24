from src.sync.incremental_sync import RealtimeIncrementalSyncEngine

def test_incremental_sync():
    engine = RealtimeIncrementalSyncEngine()
    res = engine.sync_document_delta("doc-1", "confluence", "Updated content", "oldhash")
    assert res["sync_status"] == "SUCCESSFULLY_SYNCHRONIZED"
    assert res["delta_applied"] is True
