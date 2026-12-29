"""Run and save the five project notebooks in order from the original workbook."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent
NOTEBOOKS = [
    "01_data_cleaning.ipynb",
    "02_eda.ipynb",
    "03_business_analysis.ipynb",
    "04_time_series_and_customers.ipynb",
    "05_sql_analysis.ipynb",
]


def main():
    for name in NOTEBOOKS:
        path = ROOT / name
        notebook = nbformat.read(path, as_version=4)
        NotebookClient(
            notebook, kernel_name="python3", timeout=180,
            resources={"metadata": {"path": str(ROOT)}},
        ).execute()
        nbformat.validate(notebook)
        temporary = path.with_suffix(".ipynb.tmp")
        nbformat.write(notebook, temporary)
        temporary.replace(path)
        print(f"Completed {name}")


if __name__ == "__main__":
    main()
