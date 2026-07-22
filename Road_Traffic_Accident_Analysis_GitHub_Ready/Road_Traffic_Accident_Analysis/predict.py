from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from road_accident_analysis.cli import main as package_main


if __name__ == "__main__":
    # Preserve the simple interface used in the reference repository.
    # Example: python predict.py input.csv --output outputs/predictions.csv
    if len(sys.argv) >= 2 and sys.argv[1] not in {"train", "predict"}:
        sys.argv.insert(1, "predict")
    package_main()
