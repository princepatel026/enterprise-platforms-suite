"""Analytical metrics and anomaly detection for Deployment Tracker."""
from __future__ import annotations

from collections import Counter

from app.core.stats_math import (
    detect_outliers_zscore,
    percentile,
    safe_mean,
    safe_median,
    safe_stdev,
)
from app.domain.models.deployments import DeploymentLog


class DeploymentLogAnalytics:
    """Computes summary KPIs, distributions, and outliers for Deployment Tracker."""

    @staticmethod
    def summarize(items: list[DeploymentLog]) -> dict:
        total = len(items)
        metric_vals = [float(i.duration_seconds) for i in items]
        secondary_total = sum(int(i.services_updated) for i in items)
        target_met = sum(1 for i in items if i.is_target_met())
        high_priority = sum(1 for i in items if i.is_high_priority())

        status_counts = dict(Counter(i.status for i in items))
        category_counts = dict(Counter(i.category for i in items))
        priority_counts = dict(Counter(str(i.priority) for i in items))

        outlier_indices = detect_outliers_zscore(metric_vals, threshold=2.0)
        outlier_ids = [
            items[idx].id for idx in outlier_indices if items[idx].id is not None
        ]

        return {
            "module": "deployments",
            "total_items": total,
            "target_met_count": target_met,
            "target_met_rate": round((target_met / total) * 100.0, 2) if total else 0.0,
            "high_priority_count": high_priority,
            "metric_total": int(sum(metric_vals)),
            "metric_mean": safe_mean(metric_vals),
            "metric_median": safe_median(metric_vals),
            "metric_stdev": safe_stdev(metric_vals),
            "metric_p95": percentile(metric_vals, 95.0),
            "metric_min": int(min(metric_vals)) if metric_vals else 0,
            "metric_max": int(max(metric_vals)) if metric_vals else 0,
            "secondary_total": secondary_total,
            "status_breakdown": status_counts,
            "category_breakdown": category_counts,
            "priority_breakdown": priority_counts,
            "outlier_ids": outlier_ids,
        }

    @staticmethod
    def top_performers(items: list[DeploymentLog], limit: int = 5) -> list[DeploymentLog]:
        """Return top records ordered by duration_seconds descending."""
        return sorted(items, key=lambda x: x.duration_seconds, reverse=True)[:limit]

    @staticmethod
    def group_metric_totals_by_category(items: list[DeploymentLog]) -> dict[str, int]:
        """Sum duration_seconds values grouped by category."""
        totals: dict[str, int] = {}
        for item in items:
            totals[item.category] = totals.get(item.category, 0) + item.duration_seconds
        return totals

    @staticmethod
    def completion_distribution(items: list[DeploymentLog]) -> dict[str, int]:
        """Bucket records into 0-24%, 25-49%, 50-74%, 75-99%, and 100%."""
        buckets = {"0-24": 0, "25-49": 0, "50-74": 0, "75-99": 0, "100": 0}
        for item in items:
            pct = item.progress_percent()
            if pct >= 100:
                buckets["100"] += 1
            elif pct >= 75:
                buckets["75-99"] += 1
            elif pct >= 50:
                buckets["50-74"] += 1
            elif pct >= 25:
                buckets["25-49"] += 1
            else:
                buckets["0-24"] += 1
        return buckets
