"""Tests for mathutils.statistics — 15% -> comprehensive coverage."""

import math
import pytest
from src.mathutils.statistics import Statistics


@pytest.fixture
def stats():
    return Statistics()


class TestMean:
    def test_basic(self, stats):
        assert stats.mean([1, 2, 3, 4, 5]) == 3.0

    def test_single_value(self, stats):
        assert stats.mean([42]) == 42.0

    def test_empty(self, stats):
        with pytest.raises(ValueError):
            stats.mean([])


class TestMedian:
    def test_odd_count(self, stats):
        assert stats.median([1, 3, 2]) == 2

    def test_even_count(self, stats):
        assert stats.median([1, 2, 3, 4]) == 2.5

    def test_single(self, stats):
        assert stats.median([5]) == 5

    def test_empty(self, stats):
        with pytest.raises(ValueError):
            stats.median([])


class TestMode:
    def test_single_mode(self, stats):
        assert stats.mode([1, 2, 2, 3]) == 2

    def test_multi_mode_returns_min(self, stats):
        assert stats.mode([1, 1, 2, 2]) == 1

    def test_all_same(self, stats):
        assert stats.mode([5, 5, 5]) == 5

    def test_empty(self, stats):
        with pytest.raises(ValueError):
            stats.mode([])


class TestVariance:
    def test_basic(self, stats):
        result = stats.variance([2, 4, 4, 4, 5, 5, 7, 9])
        assert abs(result - 4.571428571428571) < 1e-10

    def test_too_few_points(self, stats):
        with pytest.raises(ValueError):
            stats.variance([1])


class TestStdDev:
    def test_basic(self, stats):
        result = stats.std_dev([2, 4, 4, 4, 5, 5, 7, 9])
        expected = math.sqrt(stats.variance([2, 4, 4, 4, 5, 5, 7, 9]))
        assert abs(result - expected) < 1e-10


class TestDataRange:
    def test_basic(self, stats):
        assert stats.data_range([1, 5, 3, 9, 2]) == 8

    def test_single(self, stats):
        assert stats.data_range([5]) == 0

    def test_empty(self, stats):
        with pytest.raises(ValueError):
            stats.data_range([])


class TestPercentile:
    def test_0th(self, stats):
        assert stats.percentile([1, 2, 3, 4, 5], 0) == 1

    def test_100th(self, stats):
        assert stats.percentile([1, 2, 3, 4, 5], 100) == 5

    def test_50th(self, stats):
        assert stats.percentile([1, 2, 3, 4, 5], 50) == 3

    def test_25th(self, stats):
        result = stats.percentile([1, 2, 3, 4, 5], 25)
        assert result == 2.0

    def test_invalid_percentile(self, stats):
        with pytest.raises(ValueError, match="between 0 and 100"):
            stats.percentile([1, 2, 3], 101)

    def test_empty(self, stats):
        with pytest.raises(ValueError):
            stats.percentile([], 50)


class TestZScore:
    def test_basic(self, stats):
        data = [2, 4, 4, 4, 5, 5, 7, 9]
        z = stats.z_score(4, data)
        assert abs(z - (4 - stats.mean(data)) / stats.std_dev(data)) < 1e-10

    def test_zero_std_dev(self, stats):
        with pytest.raises(ValueError, match="zero"):
            stats.z_score(5, [5, 5, 5])
