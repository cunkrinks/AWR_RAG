def test_superdoc_structure():
    from awr_rag_v2 import normalize_doc
    d = normalize_doc({"text": "abc", "metadata": {"snap_id": 123}})
    assert "text" in d
    assert "metadata" in d