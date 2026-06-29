"""Tests for datavalidation.schema — 0% -> comprehensive coverage."""

import pytest
from src.datavalidation.schema import SchemaValidator


@pytest.fixture
def sv():
    return SchemaValidator()


class TestValidateType:
    def test_str(self, sv):
        assert sv.validate_type("hello", "str") is True
        assert sv.validate_type(123, "str") is False

    def test_int(self, sv):
        assert sv.validate_type(42, "int") is True
        assert sv.validate_type(3.14, "int") is False
        assert sv.validate_type(True, "int") is False

    def test_float(self, sv):
        assert sv.validate_type(3.14, "float") is True
        assert sv.validate_type(42, "float") is True

    def test_bool(self, sv):
        assert sv.validate_type(True, "bool") is True
        assert sv.validate_type(1, "bool") is False

    def test_list(self, sv):
        assert sv.validate_type([1, 2], "list") is True
        assert sv.validate_type("abc", "list") is False

    def test_dict(self, sv):
        assert sv.validate_type({"a": 1}, "dict") is True
        assert sv.validate_type([1], "dict") is False

    def test_unsupported_type(self, sv):
        with pytest.raises(ValueError, match="Unsupported type"):
            sv.validate_type(42, "tuple")


class TestValidateRange:
    def test_within_range(self, sv):
        assert sv.validate_range(5, min_val=0, max_val=10) is True

    def test_below_min(self, sv):
        assert sv.validate_range(-1, min_val=0) is False

    def test_above_max(self, sv):
        assert sv.validate_range(15, max_val=10) is False

    def test_no_bounds(self, sv):
        assert sv.validate_range(999) is True

    def test_at_boundary(self, sv):
        assert sv.validate_range(0, min_val=0, max_val=10) is True
        assert sv.validate_range(10, min_val=0, max_val=10) is True


class TestValidateLength:
    def test_within_range(self, sv):
        assert sv.validate_length("hello", min_len=1, max_len=10) is True

    def test_too_short(self, sv):
        assert sv.validate_length("hi", min_len=5) is False

    def test_too_long(self, sv):
        assert sv.validate_length("hello world", max_len=5) is False

    def test_no_bounds(self, sv):
        assert sv.validate_length("anything") is True


class TestValidateRequiredFields:
    def test_all_present(self, sv):
        assert sv.validate_required_fields({"a": 1, "b": 2}, ["a", "b"]) == []

    def test_missing(self, sv):
        result = sv.validate_required_fields({"a": 1}, ["a", "b", "c"])
        assert result == ["b", "c"]


class TestValidateSchema:
    def test_valid_data(self, sv):
        schema = {
            "name": {"type": "str", "required": True, "min_length": 1},
            "age": {"type": "int", "required": True, "min": 0, "max": 150},
        }
        data = {"name": "Alice", "age": 30}
        assert sv.validate_schema(data, schema) == []

    def test_missing_required(self, sv):
        schema = {"name": {"type": "str", "required": True}}
        errors = sv.validate_schema({}, schema)
        assert any("Missing required" in e for e in errors)

    def test_wrong_type(self, sv):
        schema = {"age": {"type": "int"}}
        errors = sv.validate_schema({"age": "thirty"}, schema)
        assert any("expected type" in e for e in errors)

    def test_out_of_range(self, sv):
        schema = {"score": {"type": "int", "min": 0, "max": 100}}
        errors = sv.validate_schema({"score": 150}, schema)
        assert any("out of range" in e for e in errors)

    def test_length_violation(self, sv):
        schema = {"code": {"type": "str", "min_length": 3, "max_length": 5}}
        errors = sv.validate_schema({"code": "AB"}, schema)
        assert any("length" in e for e in errors)

    def test_choices_violation(self, sv):
        schema = {"color": {"choices": ["red", "green", "blue"]}}
        errors = sv.validate_schema({"color": "yellow"}, schema)
        assert any("not in allowed choices" in e for e in errors)

    def test_choices_valid(self, sv):
        schema = {"color": {"choices": ["red", "green"]}}
        assert sv.validate_schema({"color": "red"}, schema) == []

    def test_optional_field_absent(self, sv):
        schema = {"nickname": {"type": "str"}}
        assert sv.validate_schema({}, schema) == []

    def test_range_with_bool_skipped(self, sv):
        schema = {"flag": {"type": "bool", "min": 0}}
        assert sv.validate_schema({"flag": True}, schema) == []
