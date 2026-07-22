from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd

from .config import CATEGORICAL_FEATURES, MODEL_FEATURES, NUMERIC_FEATURES


def _snake_case(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9]+", "_", value)
    return value.strip("_")


def load_collision_data(path: str | Path, *, nrows: int | None = None) -> pd.DataFrame:
    """Read a STATS19 collision CSV and normalize column names."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Collision CSV not found: {path}")
    frame = pd.read_csv(path, encoding="utf-8", low_memory=False, nrows=nrows)
    frame.columns = [_snake_case(str(column)) for column in frame.columns]
    return frame


def _first_existing(frame: pd.DataFrame, candidates: Iterable[str]) -> pd.Series:
    for candidate in candidates:
        if candidate in frame.columns:
            return frame[candidate]
    return pd.Series(np.nan, index=frame.index)


def prepare_collision_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Create model-ready variables while preserving coded STATS19 categories."""
    data = frame.copy()
    data.columns = [_snake_case(str(column)) for column in data.columns]

    if "collision_severity" not in data.columns:
        raise ValueError("Required column 'collision_severity' is missing.")

    severity = pd.to_numeric(data["collision_severity"], errors="coerce")
    data["severe"] = severity.isin([1, 2]).astype(int)

    parsed_date = pd.to_datetime(data.get("date"), errors="coerce", dayfirst=True)
    if "month" not in data.columns:
        data["month"] = parsed_date.dt.month
    else:
        data["month"] = pd.to_numeric(data["month"], errors="coerce")

    time_text = data.get("time", pd.Series(index=data.index, dtype="object")).astype(str)
    extracted_hour = pd.to_numeric(time_text.str.extract(r"^(\d{1,2})")[0], errors="coerce")
    if "hour" not in data.columns:
        data["hour"] = extracted_hour
    else:
        data["hour"] = pd.to_numeric(data["hour"], errors="coerce").fillna(extracted_hour)

    data["pedestrian_crossing"] = _first_existing(
        data,
        [
            "pedestrian_crossing_physical_facilities",
            "pedestrian_crossing",
            "pedestrian_crossing_human_control",
        ],
    )

    for column in NUMERIC_FEATURES:
        if column not in data.columns:
            data[column] = np.nan
        data[column] = pd.to_numeric(data[column], errors="coerce")

    for column in CATEGORICAL_FEATURES:
        if column not in data.columns:
            data[column] = "Unknown"
        data[column] = data[column].astype("string").fillna("Unknown")

    # The report excluded records with invalid model-critical time or speed-limit values.
    valid = data["hour"].between(0, 23, inclusive="both")
    valid &= pd.to_numeric(data["speed_limit"], errors="coerce").notna()
    data = data.loc[valid].copy()

    return data


def model_frame(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    missing = [column for column in MODEL_FEATURES + ["severe"] if column not in data.columns]
    if missing:
        raise ValueError(f"Prepared data is missing columns: {missing}")
    return data[MODEL_FEATURES].copy(), data["severe"].astype(int).copy()
