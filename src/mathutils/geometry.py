"""Geometry computation module."""

import math
from typing import Tuple


class Geometry:
    """Provides geometry calculation methods."""

    def circle_area(self, radius: float) -> float:
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return math.pi * radius ** 2

    def circle_circumference(self, radius: float) -> float:
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return 2 * math.pi * radius

    def rectangle_area(self, width: float, height: float) -> float:
        if width < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative")
        return width * height

    def rectangle_perimeter(self, width: float, height: float) -> float:
        if width < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative")
        return 2 * (width + height)

    def triangle_area(self, base: float, height: float) -> float:
        if base < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative")
        return 0.5 * base * height

    def triangle_area_heron(self, a: float, b: float, c: float) -> float:
        if a <= 0 or b <= 0 or c <= 0:
            raise ValueError("Side lengths must be positive")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle: violates triangle inequality")
        s = (a + b + c) / 2
        return math.sqrt(s * (s - a) * (s - b) * (s - c))

    def distance(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)

    def midpoint(
        self, p1: Tuple[float, float], p2: Tuple[float, float]
    ) -> Tuple[float, float]:
        return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

    def slope(self, p1: Tuple[float, float], p2: Tuple[float, float]) -> float:
        if p2[0] == p1[0]:
            raise ValueError("Slope is undefined for vertical lines")
        return (p2[1] - p1[1]) / (p2[0] - p1[0])

    def sphere_volume(self, radius: float) -> float:
        if radius < 0:
            raise ValueError("Radius cannot be negative")
        return (4 / 3) * math.pi * radius ** 3

    def cylinder_volume(self, radius: float, height: float) -> float:
        if radius < 0 or height < 0:
            raise ValueError("Dimensions cannot be negative")
        return math.pi * radius ** 2 * height
