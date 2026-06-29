"""Statistical computation module."""

import math
from typing import List


class Statistics:
    """Provides statistical computation methods."""

    def mean(self, data: List[float]) -> float:
        if not data:
            raise ValueError("Cannot compute mean of empty dataset")
        return sum(data) / len(data)

    def median(self, data: List[float]) -> float:
        if not data:
            raise ValueError("Cannot compute median of empty dataset")
        sorted_data = sorted(data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def mode(self, data: List[float]) -> float:
        if not data:
            raise ValueError("Cannot compute mode of empty dataset")
        frequency: dict[float, int] = {}
        for value in data:
            frequency[value] = frequency.get(value, 0) + 1
        max_freq = max(frequency.values())
        modes = [k for k, v in frequency.items() if v == max_freq]
        return min(modes)

    def variance(self, data: List[float]) -> float:
        if len(data) < 2:
            raise ValueError("Variance requires at least two data points")
        avg = self.mean(data)
        return sum((x - avg) ** 2 for x in data) / (len(data) - 1)

    def std_dev(self, data: List[float]) -> float:
        return math.sqrt(self.variance(data))

    def data_range(self, data: List[float]) -> float:
        if not data:
            raise ValueError("Cannot compute range of empty dataset")
        return max(data) - min(data)

    def percentile(self, data: List[float], p: float) -> float:
        if not data:
            raise ValueError("Cannot compute percentile of empty dataset")
        if not 0 <= p <= 100:
            raise ValueError("Percentile must be between 0 and 100")
        sorted_data = sorted(data)
        k = (len(sorted_data) - 1) * p / 100
        f = int(k)
        c = f + 1
        if c >= len(sorted_data):
            return sorted_data[f]
        return sorted_data[f] + (k - f) * (sorted_data[c] - sorted_data[f])

    def z_score(self, value: float, data: List[float]) -> float:
        sd = self.std_dev(data)
        if sd == 0:
            raise ValueError("Standard deviation is zero; z-score undefined")
        return (value - self.mean(data)) / sd
