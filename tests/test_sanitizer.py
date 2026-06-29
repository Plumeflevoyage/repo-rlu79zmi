"""Tests for datavalidation.sanitizer — 0% -> comprehensive coverage."""

import pytest
from src.datavalidation.sanitizer import DataSanitizer


@pytest.fixture
def sanitizer():
    return DataSanitizer()


class TestStripWhitespace:
    def test_basic(self, sanitizer):
        assert sanitizer.strip_whitespace("  hello  ") == "hello"

    def test_no_whitespace(self, sanitizer):
        assert sanitizer.strip_whitespace("hello") == "hello"


class TestNormalizeWhitespace:
    def test_multiple_spaces(self, sanitizer):
        assert sanitizer.normalize_whitespace("hello   world") == "hello world"

    def test_tabs_and_newlines(self, sanitizer):
        assert sanitizer.normalize_whitespace("a\t\n  b") == "a b"

    def test_leading_trailing(self, sanitizer):
        assert sanitizer.normalize_whitespace("  hi  ") == "hi"


class TestRemoveHtmlTags:
    def test_basic(self, sanitizer):
        assert sanitizer.remove_html_tags("<p>Hello</p>") == "Hello"

    def test_nested(self, sanitizer):
        assert sanitizer.remove_html_tags("<div><b>Hi</b></div>") == "Hi"

    def test_no_tags(self, sanitizer):
        assert sanitizer.remove_html_tags("plain text") == "plain text"


class TestEscapeHtml:
    def test_basic(self, sanitizer):
        assert sanitizer.escape_html("<script>alert('xss')</script>") == (
            "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;"
        )

    def test_ampersand(self, sanitizer):
        assert sanitizer.escape_html("a & b") == "a &amp; b"


class TestRemoveNonPrintable:
    def test_basic(self, sanitizer):
        assert sanitizer.remove_non_printable("hello\x00world") == "helloworld"

    def test_preserves_newlines_tabs(self, sanitizer):
        assert sanitizer.remove_non_printable("a\tb\nc") == "a\tb\nc"


class TestSanitizeFilename:
    def test_removes_special_chars(self, sanitizer):
        assert sanitizer.sanitize_filename('file<>:name.txt') == "file___name.txt"

    def test_strips_dots_spaces(self, sanitizer):
        assert sanitizer.sanitize_filename("...file...") == "file"

    def test_empty_result(self, sanitizer):
        assert sanitizer.sanitize_filename("...") == "unnamed"


class TestTruncateString:
    def test_no_truncation(self, sanitizer):
        assert sanitizer.truncate_string("hi", 10) == "hi"

    def test_truncation(self, sanitizer):
        assert sanitizer.truncate_string("hello world", 5) == "hello"

    def test_negative_max(self, sanitizer):
        with pytest.raises(ValueError):
            sanitizer.truncate_string("hello", -1)


class TestSanitizeDict:
    def test_basic(self, sanitizer):
        result = sanitizer.sanitize_dict(
            {"a": 1, "b": 2, "c": 3}, ["a", "c"]
        )
        assert result == {"a": 1, "c": 3}

    def test_no_match(self, sanitizer):
        result = sanitizer.sanitize_dict({"a": 1}, ["z"])
        assert result == {}


class TestClampNumber:
    def test_within_range(self, sanitizer):
        assert sanitizer.clamp_number(5, 0, 10) == 5

    def test_below_min(self, sanitizer):
        assert sanitizer.clamp_number(-5, 0, 10) == 0

    def test_above_max(self, sanitizer):
        assert sanitizer.clamp_number(15, 0, 10) == 10

    def test_invalid_range(self, sanitizer):
        with pytest.raises(ValueError):
            sanitizer.clamp_number(5, 10, 0)


class TestRemoveNulls:
    def test_basic(self, sanitizer):
        result = sanitizer.remove_nulls({"a": 1, "b": None, "c": 3})
        assert result == {"a": 1, "c": 3}

    def test_all_none(self, sanitizer):
        result = sanitizer.remove_nulls({"a": None, "b": None})
        assert result == {}


class TestFlattenList:
    def test_basic(self, sanitizer):
        assert sanitizer.flatten_list([[1, 2], [3, [4, 5]]]) == [1, 2, 3, 4, 5]

    def test_already_flat(self, sanitizer):
        assert sanitizer.flatten_list([1, 2, 3]) == [1, 2, 3]


class TestDeduplicateList:
    def test_basic(self, sanitizer):
        assert sanitizer.deduplicate_list([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_with_dicts(self, sanitizer):
        result = sanitizer.deduplicate_list([{"a": 1}, {"a": 1}])
        assert len(result) == 1

    def test_preserves_order(self, sanitizer):
        assert sanitizer.deduplicate_list([3, 1, 2, 1, 3]) == [3, 1, 2]
