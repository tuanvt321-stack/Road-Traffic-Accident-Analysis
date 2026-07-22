from __future__ import annotations

import math

import pandas as pd
from scipy.stats import chi2_contingency


def severity_summary(data: pd.DataFrame) -> pd.DataFrame:
    if "collision_severity" not in data.columns:
        raise ValueError("collision_severity is required")
    labels = {1: "Fatal", 2: "Serious", 3: "Slight"}
    severity = pd.to_numeric(data["collision_severity"], errors="coerce")
    counts = severity.map(labels).fillna("Unknown").value_counts(dropna=False)
    total = int(counts.sum())
    result = counts.rename_axis("severity").reset_index(name="count")
    result["percentage"] = result["count"] / total * 100 if total else 0.0
    return result


def grouped_severe_rate(data: pd.DataFrame, factor: str) -> pd.DataFrame:
    if factor not in data.columns or "severe" not in data.columns:
        raise ValueError(f"Columns '{factor}' and 'severe' are required")
    grouped = (
        data.groupby(factor, dropna=False)["severe"]
        .agg(collisions="size", severe_collisions="sum", severe_rate="mean")
        .reset_index()
    )
    grouped["severe_rate_pct"] = grouped["severe_rate"] * 100
    return grouped.sort_values("severe_rate_pct", ascending=False)


def chi_square_association(data: pd.DataFrame, factor: str) -> dict[str, float | int | str]:
    if factor not in data.columns or "severe" not in data.columns:
        raise ValueError(f"Columns '{factor}' and 'severe' are required")
    table = pd.crosstab(data[factor], data["severe"])
    if table.shape[0] < 2 or table.shape[1] < 2:
        raise ValueError(f"'{factor}' needs at least two categories and both target classes")
    chi2, p_value, dof, _ = chi2_contingency(table)
    n = int(table.to_numpy().sum())
    denominator = n * min(table.shape[0] - 1, table.shape[1] - 1)
    cramers_v = math.sqrt(chi2 / denominator) if denominator > 0 else 0.0
    return {
        "factor": factor,
        "chi_square": float(chi2),
        "degrees_of_freedom": int(dof),
        "p_value": float(p_value),
        "cramers_v": float(cramers_v),
        "n": n,
    }


def chi_square_table(data: pd.DataFrame, factors: list[str]) -> pd.DataFrame:
    rows = [chi_square_association(data, factor) for factor in factors]
    return pd.DataFrame(rows).sort_values("cramers_v", ascending=False)
