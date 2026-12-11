import sys
sys.path.insert(0, "src")

import pandas as pd

from time_patterns import label_day_night, label_week_part


def test_day_night_boundaries_and_invalid_hours():
    hours = pd.Series([5, 6, 17, 18, None, -1, 24, "bad"])

    result = label_day_night(hours)

    assert result.tolist() == [
        "Night",
        "Day",
        "Day",
        "Night",
        "Unknown",
        "Unknown",
        "Unknown",
        "Unknown",
    ]
    assert result.index.equals(hours.index)


def test_week_part_boundaries_and_missing_date():
    dates = pd.Series([
        "2024-01-04",  # Thursday
        "2024-01-05",  # Friday
        "2024-01-07",  # Sunday
        "2024-01-08",  # Monday
        None,
    ], index=[10, 20, 30, 40, 50])

    result = label_week_part(dates)

    assert result.tolist() == [
        "Weekday",
        "Weekend",
        "Weekend",
        "Weekday",
        "Unknown",
    ]
    assert result.index.equals(dates.index)
    