"""Basic arithmetic calculator module."""

import math


class Calculator:
    """Performs basic and advanced arithmetic operations."""

    def add(self, a: float, b: float) -> float:
        return a + b

    def subtract(self, a: float, b: float) -> float:
        return a - b

    def multiply(self, a: float, b: float) -> float:
        return a * b

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

    def power(self, base: float, exponent: float) -> float:
        return math.pow(base, exponent)

    def sqrt(self, value: float) -> float:
        if value < 0:
            raise ValueError("Cannot compute square root of a negative number")
        return math.sqrt(value)

    def factorial(self, n: int) -> int:
        if not isinstance(n, int) or n < 0:
            raise ValueError("Factorial requires a non-negative integer")
        return math.factorial(n)

    def modulo(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot compute modulo with zero divisor")
        return a % b

    def absolute(self, value: float) -> float:
        return abs(value)

    def negate(self, value: float) -> float:
        return -value
