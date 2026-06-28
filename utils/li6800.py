"""
Utilities for parsing and handling LI-6800 output files.
"""

import pandas as pd
from pathlib import Path


def parse_licor_file(filepath, skip_header_rows=None):
    """
    Parse a LI-6800 tab-delimited or Excel export into a DataFrame.

    LI-6800 files have a variable-length header block before the data table.
    Pass skip_header_rows if you know the exact count; otherwise the function
    searches for the row containing 'obs' or 'Obs' as the column header.

    Returns a DataFrame with numeric columns coerced where possible.
    """
    filepath = Path(filepath)
    suffix = filepath.suffix.lower()

    if suffix in (".xlsx", ".xls"):
        raw = pd.read_excel(filepath, header=None)
    else:
        raw = pd.read_csv(filepath, sep="\t", header=None, encoding="latin-1")

    if skip_header_rows is not None:
        header_row = skip_header_rows
    else:
        # Find the row that looks like column headers
        header_row = None
        for i, row in raw.iterrows():
            if any(str(v).strip().lower() in ("obs", "elapsed") for v in row.values):
                header_row = i
                break
        if header_row is None:
            raise ValueError(f"Could not locate data header row in {filepath.name}")

    df = pd.read_excel(filepath, header=header_row) if suffix in (".xlsx", ".xls") \
        else pd.read_csv(filepath, sep="\t", header=header_row, encoding="latin-1")

    # Drop the units row that immediately follows the header in LI-6800 exports
    if df.iloc[0].apply(lambda v: isinstance(v, str) and v.startswith(("[", "µ", "m", "°", "u", "P"))).any():
        df = df.iloc[1:].reset_index(drop=True)

    df = df.apply(pd.to_numeric, errors="ignore")
    return df


def filter_stable(df, cv_threshold=0.02, window=10, columns=("A", "gsw", "E")):
    """
    Return rows where the coefficient of variation within a rolling window
    is below cv_threshold for all specified columns.

    Useful for retaining only stable, steady-state measurements.
    """
    cols = [c for c in columns if c in df.columns]
    if not cols:
        raise ValueError(f"None of {columns} found in DataFrame columns: {list(df.columns)}")

    mask = pd.Series(True, index=df.index)
    for col in cols:
        rolling = df[col].rolling(window)
        cv = rolling.std() / rolling.mean().abs()
        mask &= cv < cv_threshold

    return df[mask].reset_index(drop=True)
