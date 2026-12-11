import pandas as pd


def label_day_night(hours):
    """Classify local clock hours as Day, Night, or Unknown.

    Args:
        hours (pandas.Series): Local hours from 0 inclusive to 24 exclusive.
            Missing or invalid values are allowed.

    Returns:
        pandas.Series: Day for 06:00-17:59, Night for other valid hours,
            and Unknown for missing or invalid values.
            Preserves the input index.
    """
    hour = pd.to_numeric(hours, errors="coerce")
    labels = pd.Series("Unknown", index=hours.index)

    valid = hour.ge(0) & hour.lt(24)
    labels.loc[valid] = "Night"
    labels.loc[valid & hour.ge(6) & hour.lt(18)] = "Day"

    return labels


def label_week_part(dates):
    """Classify local dates using the proposal's weekday/weekend definition.

    Args:
        dates (pandas.Series): Local dates or datetimes. Timezone-aware
            timestamps must already be converted to the intended local time.

    Returns:
        pandas.Series: Weekday for Monday-Thursday, Weekend for Friday-Sunday,
            and Unknown for missing or invalid dates.
            Preserves the input index.
    """
    parsed = pd.to_datetime(dates, errors="coerce")
    day_number = parsed.dt.dayofweek

    labels = pd.Series("Unknown", index=dates.index)
    labels.loc[day_number.between(0, 3)] = "Weekday"
    labels.loc[day_number.between(4, 6)] = "Weekend"

    return labels
    