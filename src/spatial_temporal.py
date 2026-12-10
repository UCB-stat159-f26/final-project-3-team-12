import re
import pandas as pd


def build_stop_location(stops_df: pd.DataFrame) -> pd.Series:
    """Construct raw location strings from BPD stop address columns.

    Combines ``StreetName`` and ``CrossStreet1`` into an intersection string when
    a cross street is present; otherwise combines ``BlockNumber`` and ``StreetName``.

    Args:
        stops_df (pd.DataFrame): DataFrame containing ``BlockNumber``,
            ``StreetName``, and ``CrossStreet1`` columns.

    Returns:
        pd.Series: Raw location strings ready for ``normalize_location``.
    """
    street = stops_df["StreetName"].fillna("").astype(str).str.strip()
    cross = stops_df["CrossStreet1"].fillna("").astype(str).str.strip()
    block = (
        pd.to_numeric(stops_df["BlockNumber"], errors="coerce")
        .dropna()
        .astype(int)
        .astype(str)
        .reindex(stops_df.index, fill_value="")
    )

    is_intersection = (street != "") & (cross != "")
    loc = pd.Series("", index=stops_df.index)
    loc[is_intersection] = street[is_intersection] + " & " + cross[is_intersection]
    loc[~is_intersection] = (block[~is_intersection] + " " + street[~is_intersection]).str.strip()
    return loc.replace("", "UNKNOWN")


def normalize_location(series: pd.Series) -> pd.Series:
    """Standardize Berkeley street blocks and intersections across BPD datasets.

    Normalizes case, whitespace, block prefixes, numbered street suffixes
    (e.g., ``7TH`` -> ``7TH ST``), and common street suffixes (``AVENUE`` -> ``AVE``).
    For intersections containing ``&`` or ``/``, sorts the intersecting streets
    alphabetically so ``A & B`` matches ``B & A``.

    Args:
        series (pd.Series): Series of raw address, block, or intersection strings.

    Returns:
        pd.Series: Standardized uppercase location strings.
    """
    suffix_map = {
        r"\bAVENUE\b": "AVE",
        r"\bAV\b": "AVE",
        r"\bSTREET\b": "ST",
        r"\bBOULEVARD\b": "BLVD",
        r"\bROAD\b": "RD",
        r"\bDRIVE\b": "DR",
        r"\bPLACE\b": "PL",
        r"\bCOURT\b": "CT",
        r"\bLANE\b": "LN",
        r"\bPARKWAY\b": "PKWY",
        r"\bMARTIN LUTHER KING JR\b": "MLK JR",
        r"\bMARTIN LUTHER KING\b": "MLK JR",
    }

    def _clean_one(val: object) -> str:
        if pd.isna(val) or str(val).strip() == "":
            return "UNKNOWN"
        text = str(val).upper().strip()
        text = re.sub(r"\bBLK\b", "BLOCK", text)
        text = re.sub(r"\s*(/|@|\bAT\b|\bAND\b)\s*", " & ", text)

        for pattern, replacement in suffix_map.items():
            text = re.sub(pattern, replacement, text)

        # Add 'ST' to bare numbered streets like '7TH' or '10TH'
        text = re.sub(
            r"\b(\d+(?:ST|ND|RD|TH))\b(?!\s+(?:ST|AVE|BLVD|RD|WAY|DR|PL))",
            r"\1 ST",
            text,
        )
        text = re.sub(r"\s+", " ", text).strip()

        # Sort intersection halves alphabetically so 'A & B' == 'B & A'
        if " & " in text:
            parts = sorted(p.strip() for p in text.split(" & ") if p.strip())
            text = " & ".join(parts)

        return text if text else "UNKNOWN"

    return series.apply(_clean_one)