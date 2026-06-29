"""Tests for collections_util.list_utils — 0% -> comprehensive coverage."""

import pytest
from src.collections_util.list_utils import ListUtils


@pytest.fixture
def lu():
    return ListUtils()


class TestChunk:
    def test_even_split(self, lu):
        assert lu.chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_split(self, lu):
        assert lu.chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_single_element_chunks(self, lu):
        assert lu.chunk([1, 2, 3], 1) == [[1], [2], [3]]

    def test_invalid_size(self, lu):
        with pytest.raises(ValueError):
            lu.chunk([1, 2], 0)

    def test_empty_list(self, lu):
        assert lu.chunk([], 3) == []


class TestFlatten:
    def test_basic(self, lu):
        assert lu.flatten([[1, 2], [3, [4, 5]]]) == [1, 2, 3, 4, 5]

    def test_already_flat(self, lu):
        assert lu.flatten([1, 2, 3]) == [1, 2, 3]

    def test_deeply_nested(self, lu):
        assert lu.flatten([[[1]], [[2]]]) == [1, 2]


class TestUnique:
    def test_basic(self, lu):
        assert lu.unique([1, 2, 2, 3, 1]) == [1, 2, 3]

    def test_no_duplicates(self, lu):
        assert lu.unique([1, 2, 3]) == [1, 2, 3]

    def test_all_same(self, lu):
        assert lu.unique([5, 5, 5]) == [5]


class TestCompact:
    def test_removes_falsy(self, lu):
        assert lu.compact([0, 1, None, "", "a", False, True]) == [0, 1, "a", True]

    def test_all_truthy(self, lu):
        assert lu.compact([1, 2, 3]) == [1, 2, 3]


class TestIntersection:
    def test_basic(self, lu):
        assert lu.intersection([1, 2, 3], [2, 3, 4]) == [2, 3]

    def test_no_overlap(self, lu):
        assert lu.intersection([1, 2], [3, 4]) == []


class TestDifference:
    def test_basic(self, lu):
        assert lu.difference([1, 2, 3], [2, 4]) == [1, 3]

    def test_no_difference(self, lu):
        assert lu.difference([1, 2], [1, 2, 3]) == []


class TestUnion:
    def test_basic(self, lu):
        assert lu.union([1, 2], [2, 3]) == [1, 2, 3]

    def test_no_overlap(self, lu):
        assert lu.union([1], [2]) == [1, 2]


class TestRotate:
    def test_basic(self, lu):
        assert lu.rotate([1, 2, 3, 4, 5], 2) == [3, 4, 5, 1, 2]

    def test_zero(self, lu):
        assert lu.rotate([1, 2, 3], 0) == [1, 2, 3]

    def test_empty(self, lu):
        assert lu.rotate([], 3) == []

    def test_full_rotation(self, lu):
        assert lu.rotate([1, 2, 3], 3) == [1, 2, 3]


class TestPartition:
    def test_basic(self, lu):
        evens, odds = lu.partition([1, 2, 3, 4, 5], lambda x: x % 2 == 0)
        assert evens == [2, 4]
        assert odds == [1, 3, 5]

    def test_all_true(self, lu):
        truthy, falsy = lu.partition([2, 4, 6], lambda x: x % 2 == 0)
        assert truthy == [2, 4, 6]
        assert falsy == []


class TestFind:
    def test_found(self, lu):
        assert lu.find([1, 2, 3, 4], lambda x: x > 2) == 3

    def test_not_found(self, lu):
        assert lu.find([1, 2], lambda x: x > 5) is None


class TestFindIndex:
    def test_found(self, lu):
        assert lu.find_index([1, 2, 3], lambda x: x == 2) == 1

    def test_not_found(self, lu):
        assert lu.find_index([1, 2], lambda x: x == 5) == -1


class TestZipWith:
    def test_basic(self, lu):
        result = lu.zip_with([1, 2, 3], [4, 5, 6], lambda a, b: a + b)
        assert result == [5, 7, 9]

    def test_different_lengths(self, lu):
        result = lu.zip_with([1, 2], [3, 4, 5], lambda a, b: a * b)
        assert result == [3, 8]


class TestSlidingWindow:
    def test_basic(self, lu):
        assert lu.sliding_window([1, 2, 3, 4], 2) == [[1, 2], [2, 3], [3, 4]]

    def test_window_equals_list(self, lu):
        assert lu.sliding_window([1, 2, 3], 3) == [[1, 2, 3]]

    def test_window_larger(self, lu):
        assert lu.sliding_window([1, 2], 5) == [[1, 2]]

    def test_empty(self, lu):
        assert lu.sliding_window([], 3) == []

    def test_invalid_size(self, lu):
        with pytest.raises(ValueError):
            lu.sliding_window([1, 2], 0)


class TestFrequencies:
    def test_basic(self, lu):
        result = lu.frequencies([1, 2, 2, 3, 3, 3])
        assert result == {1: 1, 2: 2, 3: 3}

    def test_empty(self, lu):
        assert lu.frequencies([]) == {}
