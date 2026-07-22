from __future__ import annotations

from pathlib import Path
import sys
import unittest

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from road_accident_analysis.data import load_collision_data, prepare_collision_data


class DataTests(unittest.TestCase):
    def test_prepare_collision_data(self) -> None:
        raw = pd.DataFrame(
            {
                "collision_severity": [1, 2, 3],
                "date": ["01/01/2024", "02/02/2024", "03/03/2024"],
                "time": ["00:30", "12:45", "23:15"],
                "speed_limit": [30, 60, 20],
                "latitude": [51.0, 52.0, 53.0],
                "longitude": [-1.0, -2.0, -3.0],
                "number_of_vehicles": [1, 2, 3],
            }
        )
        prepared = prepare_collision_data(raw)
        self.assertEqual(prepared["severe"].tolist(), [1, 1, 0])
        self.assertEqual(prepared["month"].astype(int).tolist(), [1, 2, 3])
        self.assertEqual(prepared["hour"].astype(int).tolist(), [0, 12, 23])

    def test_load_sample(self) -> None:
        frame = load_collision_data(ROOT / "sample_data" / "collisions_sample.csv", nrows=10)
        self.assertEqual(len(frame), 10)
        self.assertIn("collision_severity", frame.columns)


if __name__ == "__main__":
    unittest.main()
