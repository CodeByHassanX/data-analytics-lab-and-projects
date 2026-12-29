# Data Analytics Lab and Projects

A portfolio of data analytics experiments and applied projects using **Python, SQL, Excel and Power BI**.

**Author:** Muhammad Hassan Shah

**Course:** SE-417L Introduction to Data Analytics Lab

**Institution:** University of Engineering and Technology Mardan, Department of Computer Software Engineering

## Learning pathway

The labs progress from programming and exploratory analysis to data preparation, feature engineering, spreadsheet analysis and interactive dashboards. Each lab has its own README with files, workflow and run instructions. Lab 14 is excluded from this collection.

| Lab | Focus |
| --- | --- |
| [01](Lab_01_Python_Fundamentals/README.md) | Python Fundamentals |
| [02](Lab_02_EDA_Pandas_Profiling/README.md) | Exploratory Data Analysis and Profiling |
| [03](Lab_03_Missing_and_Mixed_Data/README.md) | Missing and Mixed Data |
| [04](Lab_04_Categorical_DateTime_Encoding/README.md) | Categorical and Date-Time Encoding |
| [05](Lab_05_Outlier_Analysis/README.md) | Outlier Analysis |
| [06](Lab_06_Feature_Scaling/README.md) | Feature Scaling |
| [07](Lab_07_Feature_Selection/README.md) | Feature Selection |
| [08](Lab_08_PCA_Feature_Extraction/README.md) | Principal Component Analysis |
| [09](Lab_09_Excel_Functions_Validation/README.md) | Excel Functions and Validation |
| [10](Lab_10_Excel_Tables_PivotTables/README.md) | Excel Tables and PivotTables |
| [11](Lab_11_Excel_Visualization_Dashboard/README.md) | Excel Visualization Dashboard |
| [12](Lab_12_Power_BI_Basics/README.md) | Power BI Basics |
| [13](Lab_13_Power_BI_Advanced_DAX/README.md) | Advanced Power BI and DAX |

## Applied projects

| Project | Scope |
| --- | --- |
| [Expense Analysis CEP](CEP_Expense_Analysis/README.md) | Data cleaning, descriptive statistics, distribution analysis, sampling, correlation, regression and an Excel dashboard. |
| [RetailScope](Semester_Project_RetailScope/README.md) | Retail sales and profitability analysis with Python, SQLite, customer analysis and a three-page Power BI report. |

The expense ledger is explicitly **Estimated/modelled**. Superstore represents a fictitious retailer. Findings describe these datasets and should not be presented as verified real-world expenditure or business forecasts.

## Setup

Python labs use Python 3.11+. From the repository root on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

Select this environment in JupyterLab or VS Code. Run lab notebooks from their own folder so `data/`, `results/` and `report/` paths resolve. Some introductory cells request keyboard input.

Excel labs require Microsoft Excel for formulas, validation, PivotTables and slicers. Power BI reports require Power BI Desktop. Open their imported snapshots directly; inspect and repoint local data sources before refreshing a clone. The lab READMEs document the refresh limitations.

## Repository layout

- `Lab_01_*` to `Lab_13_*`: main lab deliverables with supporting data and outputs.
- `data/`: source datasets within the relevant lab or project.
- `results/` and `analysis_output/`: generated comparison tables and analysis outputs.
- `report/`: selected public evidence plus local written submissions and PDF exports.
- `CEP_Expense_Analysis/`: expense analysis code, data, dashboard and statistical validation.
- `Semester_Project_RetailScope/`: notebooks, SQL checks, charts and Power BI report.

## Verification and reporting

Saved notebook outputs, workbook formula caches and Office/Power BI archive integrity have been inspected. These file checks are separate from a fresh end-to-end execution or Power BI source refresh. Each project documents its interpretation limits.

The creator's name is retained. University Word submissions, presentation files and report PDFs remain excluded by the existing `.gitignore`; they may be present locally without appearing on GitHub. The public READMEs link to repository content rather than requiring those private submissions.
