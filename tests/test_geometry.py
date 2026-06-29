"""Tests for mathutils.geometry — 21% -> comprehensive coverage."""

import math
import pytest
from src.mathutils.geometry import Geometry


@pytest.fixture
def geo():
    return Geometry()


class TestCircleArea:
    def test_basic(self, geo):
        assert abs(geo.circle_area(5) - math.pi * 25) < 1e-10

    def test_zero(self, geo):
        assert geo.circle_area(0) == 0

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.circle_area(-1)


class TestCircleCircumference:
    def test_basic(self, geo):
        assert abs(geo.circle_circumference(5) - 2 * math.pi * 5) < 1e-10

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.circle_circumference(-1)


class TestRectangleArea:
    def test_basic(self, geo):
        assert geo.rectangle_area(4, 5) == 20

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.rectangle_area(-1, 5)


class TestRectanglePerimeter:
    def test_basic(self, geo):
        assert geo.rectangle_perimeter(4, 5) == 18

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.rectangle_perimeter(-1, 5)


class TestTriangleArea:
    def test_basic(self, geo):
        assert geo.triangle_area(6, 4) == 12

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.triangle_area(-1, 4)


class TestTriangleAreaHeron:
    def test_basic(self, geo):
        area = geo.triangle_area_heron(3, 4, 5)
        assert abs(area - 6.0) < 1e-10

    def test_non_positive_side(self, geo):
        with pytest.raises(ValueError, match="positive"):
            geo.triangle_area_heron(0, 4, 5)

    def test_invalid_triangle(self, geo):
        with pytest.raises(ValueError, match="triangle inequality"):
            geo.triangle_area_heron(1, 2, 10)


class TestDistance:
    def test_basic(self, geo):
        assert geo.distance((0, 0), (3, 4)) == 5.0

    def test_same_point(self, geo):
        assert geo.distance((1, 1), (1, 1)) == 0.0


class TestMidpoint:
    def test_basic(self, geo):
        assert geo.midpoint((0, 0), (4, 6)) == (2, 3)


class TestSlope:
    def test_basic(self, geo):
        assert geo.slope((0, 0), (2, 4)) == 2.0

    def test_vertical(self, geo):
        with pytest.raises(ValueError, match="vertical"):
            geo.slope((1, 0), (1, 5))


class TestSphereVolume:
    def test_basic(self, geo):
        expected = (4 / 3) * math.pi * 27
        assert abs(geo.sphere_volume(3) - expected) < 1e-10

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.sphere_volume(-1)


class TestCylinderVolume:
    def test_basic(self, geo):
        expected = math.pi * 4 * 5
        assert abs(geo.cylinder_volume(2, 5) - expected) < 1e-10

    def test_negative(self, geo):
        with pytest.raises(ValueError):
            geo.cylinder_volume(-1, 5)
