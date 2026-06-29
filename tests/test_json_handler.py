"""Tests for filehandler.json_handler — 0% -> comprehensive coverage."""

import pytest
from src.filehandler.json_handler import JSONHandler


@pytest.fixture
def jh():
    return JSONHandler()


class TestParseJson:
    def test_valid(self, jh):
        result = jh.parse_json('{"a": 1}')
        assert result == {"a": 1}

    def test_invalid(self, jh):
        with pytest.raises(ValueError, match="Invalid JSON"):
            jh.parse_json("{bad json}")

    def test_array(self, jh):
        result = jh.parse_json("[1, 2, 3]")
        assert result == [1, 2, 3]


class TestToJson:
    def test_basic(self, jh):
        result = jh.to_json({"a": 1})
        assert '"a"' in result

    def test_pretty(self, jh):
        result = jh.to_json({"a": 1}, pretty=True)
        assert "\n" in result


class TestGetNested:
    def test_simple(self, jh):
        assert jh.get_nested({"a": 1}, "a") == 1

    def test_deep(self, jh):
        data = {"a": {"b": {"c": 42}}}
        assert jh.get_nested(data, "a.b.c") == 42

    def test_missing(self, jh):
        assert jh.get_nested({"a": 1}, "b", default="x") == "x"

    def test_list_index(self, jh):
        data = {"items": [10, 20, 30]}
        assert jh.get_nested(data, "items.1") == 20

    def test_invalid_list_index(self, jh):
        data = {"items": [10]}
        assert jh.get_nested(data, "items.abc", default="x") == "x"

    def test_list_index_out_of_range(self, jh):
        data = {"items": [10]}
        assert jh.get_nested(data, "items.5", default="x") == "x"

    def test_non_dict_in_path(self, jh):
        assert jh.get_nested({"a": 1}, "a.b", default="x") == "x"


class TestSetNested:
    def test_simple(self, jh):
        d = {"a": 1}
        jh.set_nested(d, "b", 2)
        assert d["b"] == 2

    def test_deep(self, jh):
        d: dict = {}
        jh.set_nested(d, "a.b.c", 42)
        assert d["a"]["b"]["c"] == 42

    def test_overwrite_non_dict(self, jh):
        d = {"a": 1}
        jh.set_nested(d, "a.b", 2)
        assert d["a"]["b"] == 2


class TestMerge:
    def test_basic(self, jh):
        result = jh.merge({"a": 1}, {"b": 2})
        assert result == {"a": 1, "b": 2}

    def test_deep_merge(self, jh):
        base = {"a": {"x": 1, "y": 2}}
        overlay = {"a": {"y": 3, "z": 4}}
        result = jh.merge(base, overlay)
        assert result == {"a": {"x": 1, "y": 3, "z": 4}}

    def test_overwrite_non_dict(self, jh):
        result = jh.merge({"a": 1}, {"a": [1, 2]})
        assert result == {"a": [1, 2]}


class TestFlatten:
    def test_basic(self, jh):
        result = jh.flatten({"a": {"b": 1}, "c": 2})
        assert result == {"a.b": 1, "c": 2}

    def test_custom_separator(self, jh):
        result = jh.flatten({"a": {"b": 1}}, separator="/")
        assert result == {"a/b": 1}


class TestDiff:
    def test_all_change_types(self, jh):
        a = {"x": 1, "y": 2}
        b = {"y": 3, "z": 4}
        changes = jh.diff(a, b)
        assert changes["x"]["action"] == "removed"
        assert changes["y"]["action"] == "changed"
        assert changes["z"]["action"] == "added"

    def test_no_changes(self, jh):
        assert jh.diff({"a": 1}, {"a": 1}) == {}


class TestFilterKeys:
    def test_include(self, jh):
        result = jh.filter_keys({"a": 1, "b": 2, "c": 3}, ["a", "c"])
        assert result == {"a": 1, "c": 3}

    def test_exclude(self, jh):
        result = jh.filter_keys({"a": 1, "b": 2, "c": 3}, ["b"], exclude=True)
        assert result == {"a": 1, "c": 3}


class TestFindByKey:
    def test_in_dict(self, jh):
        data = {"a": 1, "nested": {"a": 2}}
        result = jh.find_by_key(data, "a")
        assert 1 in result and 2 in result

    def test_in_list(self, jh):
        data = [{"a": 1}, {"a": 2}]
        result = jh.find_by_key(data, "a")
        assert result == [1, 2]

    def test_not_found(self, jh):
        assert jh.find_by_key({"x": 1}, "z") == []

    def test_scalar(self, jh):
        assert jh.find_by_key("string", "a") == []
