# SE-417L Introduction to Data Analytics Lab

University of Engineering and Technology Mardan — Department of Computer Software Engineering

This repository contains the completed laboratory experiments (matching the SE-417L Lab Manual), the Complex Engineering Problem (CEP), and the Semester Project. Lab 14 (Tableau) is excluded.

## Folder Structure

Each lab folder keeps the primary runnable deliverable at its root with supporting files organized into:
- `data/` — input CSV/Excel datasets
- `results/` — generated output CSVs
- `report/` — written reports, PDF exports, profiling HTML, and dashboard screenshots *(personal `.docx`/`.pptx` submissions and report PDFs are ignored by `.gitignore` to keep names and registration numbers out of Git)*

## Contents

| Folder | Description |
| --- | --- |
| `Lab_01_Python_Fundamentals/` | Python fundamentals, NumPy, Pandas, Seaborn, and Matplotlib |
| `Lab_02_EDA_Pandas_Profiling/` | Univariate, bivariate, multivariate analysis and Pandas Profiling |
| `Lab_03_Missing_and_Mixed_Data/` | Handling missing values and mixed data |
| `Lab_04_Categorical_DateTime_Encoding/` | Date-time parsing and categorical encoding (label, ordinal, one-hot) |
| `Lab_05_Outlier_Analysis/` | Outlier detection and treatment (Z-score, IQR, percentile) |
| `Lab_06_Feature_Scaling/` | Standardization, Min-Max, Mean, MaxAbs, and Robust scaling |
| `Lab_07_Feature_Selection/` | Forward selection and backward elimination |
| `Lab_08_PCA_Feature_Extraction/` | Feature extraction with Principal Component Analysis (Linear & Kernel PCA) |
| `Lab_09_Excel_Functions_Validation/` | Excel formulas, data validation, lookups, and text manipulation |
| `Lab_10_Excel_Tables_PivotTables/` | Structured Excel tables, PivotTables, calculated fields, and slicers |
| `Lab_11_Excel_Visualization_Dashboard/` | Excel charting techniques and sales performance dashboard |
| `Lab_12_Power_BI_Basics/` | Power BI Desktop basics, Tips analysis, and Universal Sales Dashboard with Smart Narrative |
| `Lab_13_Power_BI_Advanced_DAX/` | Advanced Power BI dashboard with DAX measures and interactive visuals |
| `CEP_Expense_Analysis/` | Complex Engineering Problem — Personal Expense Analysis (Python, Excel, Report) |
| `Semester_Project_RetailScope/` | Semester Project — RetailScope Sales & Profitability Analysis (Python, SQL, Power BI, Report, Presentation) |

## Setup

Use Python 3.11+ with the declared dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

- **Labs 1–8:** Open the `.ipynb` file inside each lab folder and run from that folder so `data/` and `results/` paths resolve.
- **Labs 9–11:** Open the `.xlsx` workbooks in Microsoft Excel.
- **Labs 12–13:** Open the `.pbix` files in Power BI Desktop; exported PDFs and reports are stored in `report/`.
- **CEP:** See `CEP_Expense_Analysis/README.txt`.
- **Semester Project:** See `Semester_Project_RetailScope/README.md`.
