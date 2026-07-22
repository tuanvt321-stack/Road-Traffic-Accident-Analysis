from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from road_accident_analysis.data import load_collision_data, prepare_collision_data
from road_accident_analysis.modeling import train_and_evaluate_models
from road_accident_analysis.statistics import severity_summary


def main() -> None:
    sample = ROOT / "sample_data" / "collisions_sample.csv"
    raw = load_collision_data(sample)
    prepared = prepare_collision_data(raw)
    summary = severity_summary(raw)
    results, split = train_and_evaluate_models(prepared, rf_estimators=30)

    payload = {
        "rows": len(prepared),
        "severity_summary": summary.to_dict(orient="records"),
        "split": split,
        "metrics": {name: result.metrics for name, result in results.items()},
    }
    print(json.dumps(payload, indent=2))
    assert len(prepared) > 0
    assert set(results) == {"logistic_regression", "random_forest"}
    print("Smoke test completed successfully.")


if __name__ == "__main__":
    main()
