"""Tests for stringutils.transformer — provides good baseline coverage."""

import pytest
from src.stringutils.transformer import StringTransformer


@pytest.fixture
def transformer():
    return StringTransformer()


class TestReverse:
    def test_basic(self, transformer):
        assert transformer.reverse("hello") == "olleh"

    def test_empty(self, transformer):
        assert transformer.reverse("") == ""


class TestCapitalizeWords:
    def test_basic(self, transformer):
        assert transformer.capitalize_words("hello world") == "Hello World"


class TestToSnakeCase:
    def test_camel_case(self, transformer):
        assert transformer.to_snake_case("camelCase") == "camel_case"

    def test_pascal_case(self, transformer):
        assert transformer.to_snake_case("PascalCase") == "pascal_case"

    def test_with_spaces(self, transformer):
        assert transformer.to_snake_case("hello world") == "hello_world"


class TestToCamelCase:
    def test_from_snake(self, transformer):
        assert transformer.to_camel_case("hello_world") == "helloWorld"

    def test_from_kebab(self, transformer):
        assert transformer.to_camel_case("hello-world") == "helloWorld"


class TestToKebabCase:
    def test_basic(self, transformer):
        assert transformer.to_kebab_case("helloWorld") == "hello-world"


class TestTruncate:
    def test_short_string(self, transformer):
        assert transformer.truncate("hi", 10) == "hi"

    def test_long_string(self, transformer):
        assert transformer.truncate("hello world", 8) == "hello..."

    def test_negative_max(self, transformer):
        with pytest.raises(ValueError):
            transformer.truncate("hello", -1)

    def test_max_less_than_suffix(self, transformer):
        assert transformer.truncate("hello world", 2) == "he"


class TestCountWords:
    def test_basic(self, transformer):
        assert transformer.count_words("hello world") == 2

    def test_empty(self, transformer):
        assert transformer.count_words("") == 0
