"""Extended tests for stringutils.transformer — cover remaining gaps at 44%."""

import pytest
from src.stringutils.transformer import StringTransformer


@pytest.fixture
def t():
    return StringTransformer()


class TestRemoveDuplicates:
    def test_basic(self, t):
        assert t.remove_duplicates("aabbc") == "abc"

    def test_no_duplicates(self, t):
        assert t.remove_duplicates("abc") == "abc"

    def test_empty(self, t):
        assert t.remove_duplicates("") == ""


class TestPadLeft:
    def test_basic(self, t):
        assert t.pad_left("hi", 5) == "   hi"

    def test_with_fill_char(self, t):
        assert t.pad_left("hi", 5, "0") == "000hi"

    def test_already_long(self, t):
        assert t.pad_left("hello", 3) == "hello"

    def test_invalid_fill_char(self, t):
        with pytest.raises(ValueError):
            t.pad_left("hi", 5, "xx")


class TestPadRight:
    def test_basic(self, t):
        assert t.pad_right("hi", 5) == "hi   "

    def test_with_fill_char(self, t):
        assert t.pad_right("hi", 5, "0") == "hi000"

    def test_already_long(self, t):
        assert t.pad_right("hello", 3) == "hello"

    def test_invalid_fill_char(self, t):
        with pytest.raises(ValueError):
            t.pad_right("hi", 5, "xx")


class TestWrapText:
    def test_basic(self, t):
        result = t.wrap_text("hello world foo bar", 11)
        assert result == ["hello world", "foo bar"]

    def test_single_word_per_line(self, t):
        result = t.wrap_text("a bb ccc", 3)
        assert result == ["a", "bb", "ccc"]

    def test_empty(self, t):
        assert t.wrap_text("", 10) == []

    def test_invalid_width(self, t):
        with pytest.raises(ValueError):
            t.wrap_text("hello", 0)

    def test_long_text(self, t):
        result = t.wrap_text("the quick brown fox jumps", 10)
        assert all(len(line) <= 15 for line in result)
        assert len(result) >= 2
