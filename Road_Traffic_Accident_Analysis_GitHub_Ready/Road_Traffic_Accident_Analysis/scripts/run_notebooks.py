from __future__ import annotations

from pathlib import Path

import nbformat
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOKS = [
    "01_Data_viewing.ipynb",
    "02_Statistical_analysis.ipynb",
    "03_Modeling.ipynb",
]


def main() -> None:
    for name in NOTEBOOKS:
        path = ROOT / name
        print(f"Executing {name}...")
        notebook = nbformat.read(path, as_version=4)
        client = NotebookClient(notebook, timeout=1200, kernel_name="python3")
        client.execute(cwd=str(ROOT))
        nbformat.write(notebook, path)
    print("All notebooks executed successfully.")


if __name__ == "__main__":
    main()
