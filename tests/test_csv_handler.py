"""Tests for filehandler.csv_handler — 0% -> comprehensive coverage."""

import pytest
from src.filehandler.csv_handler import CSVHandler


@pytest.fixture
def handler():
    return CSVHandler()


CSV_CONTENT = "name,age,city\nAlice,30,NYC\nBob,25,LA\nCharlie,35,NYC"


class TestParseCSV:
    def test_with_header(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        assert len(rows) == 3
        assert rows[0]["name"] == "Alice"
        assert rows[1]["age"] == "25"

    def test_without_header(self, handler):
        rows = handler.parse_csv("a,b\nc,d", has_header=False)
        assert len(rows) == 2
        assert rows[0]["col_0"] == "a"

    def test_empty(self, handler):
        assert handler.parse_csv("") == []


class TestGenerateCSV:
    def test_basic(self, handler):
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        result = handler.generate_csv(data)
        assert "name" in result
        assert "Alice" in result

    def test_custom_columns(self, handler):
        data = [{"name": "Alice", "age": "30", "city": "NYC"}]
        result = handler.generate_csv(data, columns=["name", "city"])
        assert "age" not in result.split("\n")[0]

    def test_empty_data(self, handler):
        assert handler.generate_csv([]) == ""


class TestFilterRows:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.filter_rows(rows, "city", "NYC")
        assert len(result) == 2

    def test_no_match(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.filter_rows(rows, "city", "SF")
        assert result == []


class TestSortRows:
    def test_ascending(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.sort_rows(rows, "name")
        assert result[0]["name"] == "Alice"

    def test_descending(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.sort_rows(rows, "name", reverse=True)
        assert result[0]["name"] == "Charlie"


class TestSelectColumns:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.select_columns(rows, ["name", "city"])
        assert "age" not in result[0]
        assert result[0]["name"] == "Alice"

    def test_missing_column(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.select_columns(rows, ["name", "missing"])
        assert result[0]["missing"] == ""


class TestAddColumn:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.add_column(rows, "country", "US")
        assert all(r["country"] == "US" for r in result)


class TestRenameColumn:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.rename_column(rows, "name", "full_name")
        assert "full_name" in result[0]
        assert "name" not in result[0]


class TestRowCount:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        assert handler.row_count(rows) == 3


class TestUniqueValues:
    def test_basic(self, handler):
        rows = handler.parse_csv(CSV_CONTENT)
        result = handler.unique_values(rows, "city")
        assert result == ["NYC", "LA"]
