import pandas as pd


def load_stops(path):
    """Load BPD stop data for 2024-2025, one row per stop.

    Args:
        path (str): Path to stops.csv.

    Returns:
        pandas.DataFrame: Stops with parsed StopDate, deduplicated on LEA_Record_ID.
    """
    stops = pd.read_csv(path)
    stops["StopDate"] = pd.to_datetime(stops["StopDate"])
    stops = stops[(stops.StopDate >= "2024-01-01") & (stops.StopDate <= "2025-12-31")]
    return stops.drop_duplicates("LEA_Record_ID")


def load_collisions(path):
    """Load BPD collision data for 2024-2025.

    Args:
        path (str): Path to collisions.csv.

    Returns:
        pandas.DataFrame: Collisions with parsed local Date column.
    """
    col = pd.read_csv(path, encoding="utf-8-sig")
    col["Date"] = pd.to_datetime(col["Date"])
    return col[(col.Date >= "2024-01-01") & (col.Date <= "2025-12-31")]


def load_calls(path):
    """Load BPD calls for service for 2024-2025, in Pacific time.

    Args:
        path (str): Path to calls_for_service.csv.

    Returns:
        pandas.DataFrame: Calls with CreateDatetime converted to America/Los_Angeles.
    """
    cfs = pd.read_csv(path, encoding="utf-8-sig")
    cfs["CreateDatetime"] = (
        pd.to_datetime(cfs["CreateDatetime"], utc=True)
        .dt.tz_convert("America/Los_Angeles")
    )
    return cfs[(cfs.CreateDatetime >= "2024-01-01") & (cfs.CreateDatetime < "2026-01-01")]
