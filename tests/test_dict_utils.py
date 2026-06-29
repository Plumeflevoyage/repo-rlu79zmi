"""Tests for collections_util.dict_utils — 0% -> comprehensive coverage."""

import pytest
from src.collections_util.dict_utils import DictUtils


@pytest.fixture
def du():
    return DictUtils()


class TestInvert:
    def test_basic(self, du):
        assert du.invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}

    def test_empty(self, du):
        assert du.invert({}) == {}


class TestDeepCopy:
    def test_nested_dict(self, du):
        original = {"a": {"b": 1}}
        copy = du.deep_copy(original)
        copy["a"]["b"] = 99
        assert original["a"]["b"] == 1

    def test_with_list(self, du):
        original = {"x": [1, 2, 3]}
        copy = du.deep_copy(original)
        copy["x"].append(4)
        assert original["x"] == [1, 2, 3]

    def test_scalar_values(self, du):
        original = {"a": 1, "b": "hello"}
        copy = du.deep_copy(original)
        assert copy == original


class TestPick:
    def test_basic(self, du):
        assert du.pick({"a": 1, "b": 2, "c": 3}, ["a", "c"]) == {"a": 1, "c": 3}

    def test_missing_keys(self, du):
        assert du.pick({"a": 1}, ["a", "z"]) == {"a": 1}

    def test_empty(self, du):
        assert du.pick({}, ["a"]) == {}


class TestOmit:
    def test_basic(self, du):
        assert du.omit({"a": 1, "b": 2, "c": 3}, ["b"]) == {"a": 1, "c": 3}

    def test_missing_keys(self, du):
        assert du.omit({"a": 1}, ["z"]) == {"a": 1}


class TestMapValues:
    def test_basic(self, du):
        result = du.map_values({"a": 1, "b": 2}, lambda v: v * 2)
        assert result == {"a": 2, "b": 4}


class TestMapKeys:
    def test_basic(self, du):
        result = du.map_keys({"a": 1, "b": 2}, str.upper)
        assert result == {"A": 1, "B": 2}


class TestFilterValues:
    def test_basic(self, du):
        result = du.filter_values({"a": 1, "b": 5, "c": 3}, lambda v: v > 2)
        assert result == {"b": 5, "c": 3}

    def test_none_pass(self, du):
        result = du.filter_values({"a": 1}, lambda v: v > 10)
        assert result == {}


class TestGroupBy:
    def test_basic(self, du):
        items = [
            {"type": "a", "val": 1},
            {"type": "b", "val": 2},
            {"type": "a", "val": 3},
        ]
        result = du.group_by(items, "type")
        assert len(result["a"]) == 2
        assert len(result["b"]) == 1

    def test_missing_key(self, du):
        items = [{"val": 1}]
        result = du.group_by(items, "type")
        assert None in result


class TestGetPath:
    def test_simple(self, du):
        assert du.get_path({"a": 1}, "a") == 1

    def test_nested(self, du):
        assert du.get_path({"a": {"b": {"c": 42}}}, "a.b.c") == 42

    def test_missing(self, du):
        assert du.get_path({"a": 1}, "b", default="nope") == "nope"

    def test_non_dict_in_path(self, du):
        assert du.get_path({"a": 1}, "a.b", default="x") == "x"


class TestSetPath:
    def test_simple(self, du):
        d = {"a": 1}
        du.set_path(d, "b", 2)
        assert d == {"a": 1, "b": 2}

    def test_nested(self, du):
        d: dict = {}
        du.set_path(d, "a.b.c", 42)
        assert d == {"a": {"b": {"c": 42}}}

    def test_overwrite_non_dict(self, du):
        d = {"a": 1}
        du.set_path(d, "a.b", 2)
        assert d == {"a": {"b": 2}}


class TestDiff:
    def test_basic(self, du):
        added, removed, changed = du.diff({"a": 1, "b": 2}, {"b": 3, "c": 4})
        assert added == ["c"]
        assert removed == ["a"]
        assert changed == ["b"]

    def test_identical(self, du):
        added, removed, changed = du.diff({"a": 1}, {"a": 1})
        assert added == removed == changed == []


class TestFlatten:
    def test_basic(self, du):
        result = du.flatten({"a": {"b": 1, "c": {"d": 2}}, "e": 3})
        assert result == {"a.b": 1, "a.c.d": 2, "e": 3}

    def test_flat_dict(self, du):
        result = du.flatten({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}

    def test_custom_separator(self, du):
        result = du.flatten({"a": {"b": 1}}, sep="/")
        assert result == {"a/b": 1}
