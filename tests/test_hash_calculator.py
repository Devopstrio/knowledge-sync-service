from src.delta.hash_calculator import DocumentDeltaCalculator

def test_hash_calculator_changed():
    calc = DocumentDeltaCalculator()
    res = calc.calculate_delta_fingerprint("doc-1", "New Content", existing_hash="oldhash")
    assert res["content_changed"] is True
    assert res["reindex_required"] is True

def test_hash_calculator_unchanged():
    calc = DocumentDeltaCalculator()
    content = "Same Content"
    import hashlib
    existing = hashlib.sha256(content.encode("utf-8")).hexdigest()
    res = calc.calculate_delta_fingerprint("doc-1", content, existing_hash=existing)
    assert res["content_changed"] is False
    assert res["reindex_required"] is False
