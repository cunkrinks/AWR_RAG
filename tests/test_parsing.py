def test_safe_split():
    from utils.parsing import safe_split
    assert safe_split("A B C") == ["A", "B", "C"]
    assert safe_split("") == []