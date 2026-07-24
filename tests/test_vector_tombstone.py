from src.invalidation.vector_tombstone import VectorTombstoneManager

def test_tombstone_manager():
    mgr = VectorTombstoneManager()
    res = mgr.apply_vector_tombstone("knowledge-base", "doc-1", soft_delete=True)
    assert res["status"] == "VECTOR_INVALIDATED"
    assert res["mode"] == "SOFT_DELETE_TOMBSTONE"
