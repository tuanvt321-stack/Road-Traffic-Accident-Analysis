from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def save_severity_distribution(summary: pd.DataFrame, output: str | Path) -> Path:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(summary["severity"], summary["count"])
    ax.set_title("Distribution of Collision Severity")
    ax.set_xlabel("Severity")
    ax.set_ylabel("Number of collisions")
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    return output


def save_grouped_rate(grouped: pd.DataFrame, factor: str, output: str | Path, *, top_n: int = 15) -> Path:
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    plot_data = grouped.head(top_n).sort_values("severe_rate_pct")
    fig, ax = plt.subplots(figsize=(9, 6))
    ax.barh(plot_data[factor].astype(str), plot_data["severe_rate_pct"])
    ax.set_title(f"Severe Collision Rate by {factor}")
    ax.set_xlabel("Fatal or serious collisions (%)")
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    return output
