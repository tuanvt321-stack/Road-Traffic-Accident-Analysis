from __future__ import annotations

from pathlib import Path
import sys
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from road_accident_analysis.statistics import chi_square_association, grouped_severe_rate


class StatisticsTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = pd.DataFrame(
            {
                "factor": ["A", "A", "A", "B", "B", "B", "B", "B"],
                "severe": [0, 0, 1, 0, 1, 1, 1, 1],
            }
        )

    def test_grouped_rate(self) -> None:
        grouped = grouped_severe_rate(self.data, "factor")
        self.assertIn("severe_rate_pct", grouped.columns)
        self.assertEqual(grouped.iloc[0]["factor"], "B")

    def test_chi_square(self) -> None:
        result = chi_square_association(self.data, "factor")
        self.assertGreaterEqual(result["cramers_v"], 0.0)
        self.assertEqual(result["n"], len(self.data))


if __name__ == "__main__":
    unittest.main()
