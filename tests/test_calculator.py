"""Tests for mathutils.calculator — provides good baseline coverage."""

import math
import pytest
from src.mathutils.calculator import Calculator


@pytest.fixture
def calc():
    return Calculator()


class TestAdd:
    def test_positive_numbers(self, calc):
        assert calc.add(2, 3) == 5

    def test_negative_numbers(self, calc):
        assert calc.add(-1, -2) == -3

    def test_zero(self, calc):
        assert calc.add(0, 0) == 0

    def test_floats(self, calc):
        assert calc.add(1.5, 2.5) == 4.0


class TestSubtract:
    def test_basic(self, calc):
        assert calc.subtract(5, 3) == 2

    def test_negative_result(self, calc):
        assert calc.subtract(3, 5) == -2


class TestMultiply:
    def test_basic(self, calc):
        assert calc.multiply(3, 4) == 12

    def test_by_zero(self, calc):
        assert calc.multiply(5, 0) == 0


class TestDivide:
    def test_basic(self, calc):
        assert calc.divide(10, 2) == 5

    def test_division_by_zero(self, calc):
        with pytest.raises(ZeroDivisionError):
            calc.divide(10, 0)

    def test_float_division(self, calc):
        assert calc.divide(7, 2) == 3.5


class TestPower:
    def test_basic(self, calc):
        assert calc.power(2, 3) == 8.0

    def test_zero_exponent(self, calc):
        assert calc.power(5, 0) == 1.0


class TestSqrt:
    def test_basic(self, calc):
        assert calc.sqrt(9) == 3.0

    def test_negative(self, calc):
        with pytest.raises(ValueError):
            calc.sqrt(-1)


class TestFactorial:
    def test_basic(self, calc):
        assert calc.factorial(5) == 120

    def test_zero(self, calc):
        assert calc.factorial(0) == 1

    def test_negative(self, calc):
        with pytest.raises(ValueError):
            calc.factorial(-1)

    def test_non_integer(self, calc):
        with pytest.raises(ValueError):
            calc.factorial(3.5)


class TestModulo:
    def test_basic(self, calc):
        assert calc.modulo(10, 3) == 1

    def test_zero_divisor(self, calc):
        with pytest.raises(ZeroDivisionError):
            calc.modulo(10, 0)


class TestAbsolute:
    def test_positive(self, calc):
        assert calc.absolute(5) == 5

    def test_negative(self, calc):
        assert calc.absolute(-5) == 5


class TestNegate:
    def test_positive(self, calc):
        assert calc.negate(5) == -5

    def test_negative(self, calc):
        assert calc.negate(-5) == 5
