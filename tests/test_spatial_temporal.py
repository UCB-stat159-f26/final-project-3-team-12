import pandas as pd
from src.spatial_temporal import (
    build_stop_location,
    normalize_location,
    label_academic_period,
)


def test_build_stop_location():
    df = pd.DataFrame({
        "BlockNumber": [2600.0, None, None],
        "StreetName": ["Shattuck Ave", "Telegraph Ave", None],
        "CrossStreet1": [None, "Durant Ave", None],
    })
    expected = pd.Series(["2600 Shattuck Ave", "Telegraph Ave & Durant Ave", "UNKNOWN"])
    pd.testing.assert_series_equal(build_stop_location(df), expected)


def test_normalize_location():
    raw = pd.Series([
        "Channing Way & Shattuck Avenue",
        "SHATTUCK AVE / CHANNING WAY",
        "1800 7th",
        None,
    ])
    expected = pd.Series([
        "CHANNING WAY & SHATTUCK AVE",
        "CHANNING WAY & SHATTUCK AVE",
        "1800 7TH ST",
        "UNKNOWN",
    ])
    pd.testing.assert_series_equal(normalize_location(raw), expected)


def test_label_academic_period():
    dates = pd.Series(["2024-03-15", "2024-07-10", "2024-12-28", "2025-10-01"])
    expected = pd.Series(["In Session", "Break", "Break", "In Session"])
    pd.testing.assert_series_equal(label_academic_period(dates), expected)


def test_label_academic_period_timezone_aware():
    tz_dates = pd.to_datetime(
        pd.Series(["2024-09-01 14:30:00-07:00", "2024-06-15 09:00:00-07:00"])
    )
    expected = pd.Series(["In Session", "Break"])
    pd.testing.assert_series_equal(label_academic_period(tz_dates), expected)