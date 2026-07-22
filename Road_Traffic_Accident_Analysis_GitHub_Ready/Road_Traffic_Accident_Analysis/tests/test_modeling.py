from __future__ import annotations

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from road_accident_analysis.data import load_collision_data, prepare_collision_data
from road_accident_analysis.modeling import grouped_random_forest_importance, train_and_evaluate_models


class ModelingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        raw = load_collision_data(ROOT / "sample_data" / "collisions_sample.csv", nrows=300)
        cls.data = prepare_collision_data(raw)

    def test_train_models(self) -> None:
        results, split = train_and_evaluate_models(self.data, rf_estimators=20)
        self.assertEqual(set(results), {"logistic_regression", "random_forest"})
        self.assertGreater(split["train_rows"], split["test_rows"])
        for result in results.values():
            self.assertIn("roc_auc", result.metrics)

    def test_grouped_importance(self) -> None:
        results, _ = train_and_evaluate_models(self.data, rf_estimators=10)
        importance = grouped_random_forest_importance(results["random_forest"].pipeline)
        self.assertIn("importance_pct", importance.columns)
        self.assertGreater(len(importance), 0)


if __name__ == "__main__":
    unittest.main()
