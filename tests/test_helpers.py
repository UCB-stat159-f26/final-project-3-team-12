import sys
sys.path.insert(0, "src")

import pandas as pd
from data_loading import monthly_counts, traffic_stops
from saturday_game_helpers import get_saturdays, count_per_day


def test_monthly_counts_counts_each_month():
    df = pd.DataFrame({"date": pd.to_datetime(["2024-01-05", "2024-01-20", "2024-02-02"])})
    result = monthly_counts(df, "date", "n")
    assert result["n"].tolist() == [2, 1]
    assert len(result) == 2


def test_traffic_stops_drops_missing_violation_type():
    df = pd.DataFrame({"TrafficViolationType": ["Moving violation", None, "Equipment violation"]})
    result = traffic_stops(df)
    assert len(result) == 2
    assert result["TrafficViolationType"].notna().all()


def test_get_saturdays_returns_only_saturdays():
    days = get_saturdays("2024-08-24", "2024-09-14")
    assert len(days) == 4
    assert all(day.dayofweek == 5 for day in days)


def test_count_per_day_counts_rows_on_each_day():
    df = pd.DataFrame({"when": pd.to_datetime(["2024-09-14 10:00", "2024-09-14 22:00", "2024-09-15 01:00"])})
    counts = count_per_day(df, "when")
    assert counts[pd.Timestamp("2024-09-14")] == 2
    assert counts[pd.Timestamp("2024-09-15")] == 1
