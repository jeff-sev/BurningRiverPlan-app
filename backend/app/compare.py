"""Planned-vs-actual mileage comparison between plan_data.WEEKS and Strava activities."""

from __future__ import annotations

import re
from datetime import date, datetime, timedelta
from typing import Any

METERS_PER_MILE = 1609.34

# Strava activity types we count as "running" toward the plan.
RUNNING_TYPES = {"Run", "TrailRun", "VirtualRun"}


def parse_miles_range(text: str) -> tuple[float | None, float | None]:
    """Pull the low/high mileage out of strings like '38–42 mi' or '10–12 mi + Race'."""
    numbers = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)]
    if not numbers:
        return (None, None)
    return (numbers[0], numbers[-1])


def _activity_date(activity: dict[str, Any]) -> date:
    raw = activity.get("start_date_local") or activity["start_date"]
    return datetime.fromisoformat(raw.replace("Z", "+00:00")).date()


def compare_weeks(weeks: list[dict[str, Any]], activities: list[dict[str, Any]]) -> list[dict[str, Any]]:
    runs = [a for a in activities if a.get("type") in RUNNING_TYPES or a.get("sport_type") in RUNNING_TYPES]

    results = []
    for week in weeks:
        start = date.fromisoformat(week["start_date"])
        end = date.fromisoformat(week["end_date"])
        week_runs = [a for a in runs if start <= _activity_date(a) <= end]

        actual_miles = sum(a.get("distance", 0) for a in week_runs) / METERS_PER_MILE
        planned_low, planned_high = parse_miles_range(week["total_miles"])

        results.append(
            {
                "number": week["number"],
                "title": week["title"],
                "start_date": week["start_date"],
                "end_date": week["end_date"],
                "planned_low_miles": planned_low,
                "planned_high_miles": planned_high,
                "actual_miles": round(actual_miles, 1),
                "activity_count": len(week_runs),
                "activities": [
                    {
                        "id": a.get("id"),
                        "name": a.get("name"),
                        "date": _activity_date(a).isoformat(),
                        "miles": round(a.get("distance", 0) / METERS_PER_MILE, 2),
                        "moving_time_s": a.get("moving_time"),
                        "type": a.get("type"),
                    }
                    for a in sorted(week_runs, key=_activity_date)
                ],
            }
        )
    return results


def plan_date_bounds(weeks: list[dict[str, Any]]) -> tuple[int, int]:
    """Unix timestamps spanning the whole plan, for the Strava `after`/`before` params."""
    start = date.fromisoformat(min(w["start_date"] for w in weeks))
    end = date.fromisoformat(max(w["end_date"] for w in weeks)) + timedelta(days=1)
    after = int(datetime(start.year, start.month, start.day).timestamp())
    before = int(datetime(end.year, end.month, end.day).timestamp())
    return after, before
