"""Tests for stringutils.validator — 26% -> comprehensive coverage."""

import pytest
from src.stringutils.validator import StringValidator


@pytest.fixture
def sv():
    return StringValidator()


class TestIsEmail:
    def test_valid(self, sv):
        assert sv.is_email("user@example.com") is True

    def test_invalid(self, sv):
        assert sv.is_email("not-an-email") is False

    def test_missing_domain(self, sv):
        assert sv.is_email("user@") is False


class TestIsUrl:
    def test_valid_http(self, sv):
        assert sv.is_url("http://example.com") is True

    def test_valid_https(self, sv):
        assert sv.is_url("https://example.com/path") is True

    def test_invalid(self, sv):
        assert sv.is_url("not a url") is False


class TestIsPalindrome:
    def test_basic(self, sv):
        assert sv.is_palindrome("racecar") is True

    def test_with_spaces_and_punctuation(self, sv):
        assert sv.is_palindrome("A man, a plan, a canal: Panama") is True

    def test_not_palindrome(self, sv):
        assert sv.is_palindrome("hello") is False


class TestIsNumeric:
    def test_integer(self, sv):
        assert sv.is_numeric("42") is True

    def test_float(self, sv):
        assert sv.is_numeric("3.14") is True

    def test_negative(self, sv):
        assert sv.is_numeric("-5") is True

    def test_non_numeric(self, sv):
        assert sv.is_numeric("abc") is False


class TestIsAlpha:
    def test_valid(self, sv):
        assert sv.is_alpha("hello") is True

    def test_with_digits(self, sv):
        assert sv.is_alpha("hello123") is False

    def test_empty(self, sv):
        assert sv.is_alpha("") is False


class TestIsAlphanumeric:
    def test_valid(self, sv):
        assert sv.is_alphanumeric("hello123") is True

    def test_with_special(self, sv):
        assert sv.is_alphanumeric("hello!") is False

    def test_empty(self, sv):
        assert sv.is_alphanumeric("") is False


class TestContainsOnly:
    def test_valid(self, sv):
        assert sv.contains_only("aabbc", "abc") is True

    def test_invalid(self, sv):
        assert sv.contains_only("abcd", "abc") is False

    def test_empty_text(self, sv):
        assert sv.contains_only("", "abc") is True


class TestHasMinimumLength:
    def test_meets_minimum(self, sv):
        assert sv.has_minimum_length("hello", 5) is True

    def test_below_minimum(self, sv):
        assert sv.has_minimum_length("hi", 5) is False


class TestHasUppercase:
    def test_has(self, sv):
        assert sv.has_uppercase("Hello") is True

    def test_not_has(self, sv):
        assert sv.has_uppercase("hello") is False


class TestHasLowercase:
    def test_has(self, sv):
        assert sv.has_lowercase("Hello") is True

    def test_not_has(self, sv):
        assert sv.has_lowercase("HELLO") is False


class TestHasDigit:
    def test_has(self, sv):
        assert sv.has_digit("abc123") is True

    def test_not_has(self, sv):
        assert sv.has_digit("abc") is False


class TestHasSpecialChar:
    def test_has(self, sv):
        assert sv.has_special_char("hello!") is True

    def test_not_has(self, sv):
        assert sv.has_special_char("hello") is False


class TestIsStrongPassword:
    def test_strong(self, sv):
        assert sv.is_strong_password("Str0ng!Pass") is True

    def test_too_short(self, sv):
        assert sv.is_strong_password("Ab1!") is False

    def test_no_uppercase(self, sv):
        assert sv.is_strong_password("weakpass1!") is False

    def test_no_lowercase(self, sv):
        assert sv.is_strong_password("WEAKPASS1!") is False

    def test_no_digit(self, sv):
        assert sv.is_strong_password("WeakPass!!") is False

    def test_no_special(self, sv):
        assert sv.is_strong_password("WeakPass11") is False


class TestIsIpAddress:
    def test_valid(self, sv):
        assert sv.is_ip_address("192.168.1.1") is True

    def test_valid_zeros(self, sv):
        assert sv.is_ip_address("0.0.0.0") is True

    def test_out_of_range(self, sv):
        assert sv.is_ip_address("256.0.0.1") is False

    def test_too_few_parts(self, sv):
        assert sv.is_ip_address("192.168.1") is False

    def test_non_numeric(self, sv):
        assert sv.is_ip_address("abc.def.ghi.jkl") is False

    def test_leading_zeros(self, sv):
        assert sv.is_ip_address("01.02.03.04") is False
