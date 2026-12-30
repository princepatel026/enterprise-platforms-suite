"""Pure statistical utility functions used across analytics engines."""
from __future__ import annotations

import math
import statistics


def safe_mean(values: list[float]) -> float:
    return round(statistics.fmean(values), 2) if values else 0.0


def safe_median(values: list[float]) -> float:
    return round(float(statistics.median(values)), 2) if values else 0.0


def safe_stdev(values: list[float]) -> float:
    return round(float(statistics.stdev(values)), 2) if len(values) >= 2 else 0.0


def percentile(values: list[float], pct: float) -> float:
    if not values:
        return 0.0
    ordered = sorted(values)
    k = (len(ordered) - 1) * (max(0.0, min(100.0, pct)) / 100.0)
    f = math.floor(k)
    c = math.ceil(k)
    if f == c:
        return round(float(ordered[int(k)]), 2)
    return round(float(ordered[f] * (c - k) + ordered[c] * (k - f)), 2)


def detect_outliers_zscore(values: list[float], threshold: float = 2.0) -> list[int]:
    if len(values) < 3:
        return []
    mean = statistics.fmean(values)
    sd = statistics.stdev(values)
    if sd == 0:
        return []
    return [i for i, v in enumerate(values) if abs((v - mean) / sd) > threshold]


def attainment_ratio(metric: float, target: float) -> float:
    if target <= 0:
        return 0.0
    return round((metric / target) * 100.0, 2)
