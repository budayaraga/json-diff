from jsondiff.engine import DiffEngine, MergeEngine, extract_path

def test_diff_equal():
    e = DiffEngine()
    assert e.diff({"a": 1}, {"a": 1}) == []

def test_diff_changed():
    e = DiffEngine()
    d = e.diff({"a": 1}, {"a": 2})
    assert len(d) == 1
    assert d[0]["type"] == "changed"

def test_diff_added_key():
    e = DiffEngine()
    d = e.diff({"a": 1}, {"a": 1, "b": 2})
    assert any(x["type"] == "added" for x in d)

def test_merge():
    e = MergeEngine()
    result = e.merge({"a": 1, "b": 2}, {"b": 3, "c": 4})
    assert result == {"a": 1, "b": 3, "c": 4}

def test_extract_path():
    data = {"users": [{"name": "Alice"}]}
    assert extract_path(data, "users.0.name") == "Alice"
