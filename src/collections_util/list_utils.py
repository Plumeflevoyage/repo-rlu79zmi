"""List utility functions."""

from typing import Any, Callable, List, Optional, TypeVar

T = TypeVar("T")


class ListUtils:
    """Utility methods for list manipulation."""

    def chunk(self, lst: List[T], size: int) -> List[List[T]]:
        if size <= 0:
            raise ValueError("Chunk size must be positive")
        return [lst[i : i + size] for i in range(0, len(lst), size)]

    def flatten(self, lst: List[Any]) -> List[Any]:
        result: List[Any] = []
        for item in lst:
            if isinstance(item, list):
                result.extend(self.flatten(item))
            else:
                result.append(item)
        return result

    def unique(self, lst: List[Any]) -> List[Any]:
        seen: set[Any] = set()
        result: List[Any] = []
        for item in lst:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result

    def compact(self, lst: List[Any]) -> List[Any]:
        return [x for x in lst if x is not None and x != "" and x is not False]

    def intersection(self, a: List[Any], b: List[Any]) -> List[Any]:
        b_set = set(b)
        return [x for x in a if x in b_set]

    def difference(self, a: List[Any], b: List[Any]) -> List[Any]:
        b_set = set(b)
        return [x for x in a if x not in b_set]

    def union(self, a: List[Any], b: List[Any]) -> List[Any]:
        return self.unique(a + b)

    def rotate(self, lst: List[T], n: int) -> List[T]:
        if not lst:
            return lst
        n = n % len(lst)
        return lst[n:] + lst[:n]

    def partition(
        self, lst: List[T], predicate: Callable[[T], bool]
    ) -> tuple[List[T], List[T]]:
        truthy: List[T] = []
        falsy: List[T] = []
        for item in lst:
            if predicate(item):
                truthy.append(item)
            else:
                falsy.append(item)
        return truthy, falsy

    def find(
        self, lst: List[T], predicate: Callable[[T], bool]
    ) -> Optional[T]:
        for item in lst:
            if predicate(item):
                return item
        return None

    def find_index(
        self, lst: List[T], predicate: Callable[[T], bool]
    ) -> int:
        for i, item in enumerate(lst):
            if predicate(item):
                return i
        return -1

    def zip_with(
        self, a: List[Any], b: List[Any], func: Callable[[Any, Any], Any]
    ) -> List[Any]:
        return [func(x, y) for x, y in zip(a, b)]

    def sliding_window(self, lst: List[T], size: int) -> List[List[T]]:
        if size <= 0:
            raise ValueError("Window size must be positive")
        if size > len(lst):
            return [lst[:]] if lst else []
        return [lst[i : i + size] for i in range(len(lst) - size + 1)]

    def frequencies(self, lst: List[Any]) -> dict[Any, int]:
        counts: dict[Any, int] = {}
        for item in lst:
            counts[item] = counts.get(item, 0) + 1
        return counts
