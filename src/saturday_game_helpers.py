import pandas as pd

# Cal home football Saturdays (source: calbears.com schedules)
GAME_DATES = [
    "2024-08-31", "2024-09-14", "2024-10-05", "2024-10-19",
    "2024-10-26", "2024-11-16", "2024-11-23",
    "2025-09-06", "2025-09-13", "2025-10-04", "2025-11-01", "2025-11-29",
]


def get_saturdays(start, end):
    """Return every Saturday between two dates.

    Args:
        start (str): First date, e.g. "2024-08-24".
        end (str): Last date, e.g. "2024-12-07".

    Returns:
        pandas.DatetimeIndex: The Saturdays in that range.
    """
    return pd.date_range(start, end, freq="W-SAT")


def count_per_day(df, date_col):
    """Count how many rows happened on each calendar day.

    Args:
        df (pandas.DataFrame): Data with a date column.
        date_col (str): Name of the date column.

    Returns:
        pandas.Series: Index is the day, value is the number of rows.
    """
    dates = pd.to_datetime(df[date_col])
    if dates.dt.tz is not None:
        dates = dates.dt.tz_localize(None)  # keep the Pacific time date
    return dates.dt.normalize().value_counts()
