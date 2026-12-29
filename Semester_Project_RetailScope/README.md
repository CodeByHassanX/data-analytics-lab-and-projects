# RetailScope | Sales and Profitability Analysis

RetailScope uses the Orders sheet of Tableau Public Superstore, checks People as a region lookup, and deduplicates the Returns sheet by order ID to investigate sales, reported profit, discount exposure, fulfillment and customer concentration. The source represents a fictitious U.S. retailer. Currency is USD, and the source file is preserved.

## What to open

| Path | Purpose |
| --- | --- |
| `python/data/superstore.xls` | Original workbook. One row is an order line. |
| `python/01_data_cleaning.ipynb` | Data dictionary, validation, feature engineering and cleaned data export. |
| `python/02_eda.ipynb` | Distributions, outliers, relationships, segment comparisons and concentration. |
| `python/03_business_analysis.ipynb` | Product profitability, discount exposure, market performance, dispatch and order-level returns. |
| `python/04_time_series_and_customers.ipynb` | Trends, seasonality, customer tiers and historical RFM. |
| `python/05_sql_analysis.ipynb` | SQLite queries and numerical checks against pandas. |
| `python/analysis_output/` | Regenerated CSVs, reconciliation results and high-resolution charts. |
| `powerbi/RetailScope.pbix` | Three-page report using the validated embedded snapshot. |
| `powerbi/RetailScope_reconciliation.dax` | Read-only KPI and discount band checks for the Power BI model. |
| Local final report (excluded from Git) | University submission with findings and dashboard screenshots. |
| Local presentation (excluded from Git) | Evaluation deck with 11 main slides and 2 appendix slides. |
| `python/analysis_output/charts/` | Regenerated analysis figures; dashboard captures are embedded in the report and presentation. |
| `PROJECT_REVIEW.md` | Verification evidence and remaining interaction limits. |

## Reproduce the analysis

The checked environment used Python 3.11. From the project root on Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe python/run_notebooks.py
```

The runner executes notebooks 01 through 05 in sequence from the workbook and saves their executed outputs. CSVs and PNGs are written under `python/analysis_output/`. To work interactively, run `.\.venv\Scripts\python.exe -m jupyterlab` and open the same notebooks in order.

## Metric definitions

- An order line is one row. Orders, customers and products are distinct ID counts.
- Weighted margin is total reported profit divided by total sales.
- Shipping performance uses the maximum line-level order-to-ship days in each order and service class. It measures dispatch time.
- The 30% trigger is a historical review split. Past losses are not forecast savings.
- Calendar-edge periods remain in observed totals and charts. Growth and rolling calculations omit incomplete comparisons and zero denominators.
- RFM uses the day after the last observed order as the reference date, distinct order count as frequency and observed sales as monetary value.

## Power BI demonstration

Open `powerbi/RetailScope.pbix` in Power BI Desktop. It contains **Executive overview**, **Pricing and products**, and **Markets and fulfillment**. The four slicers shown on the overview are year, customer segment, ship mode and region. Run the supplied DAX in DAX Query View for the stored model. Customer tiers and RFM are in notebook 04. Return analysis is in notebook 03. Full filter interactions, drill-through and refresh against a changed workbook remain outside the verified scope.

## Repository availability

The data, analysis code, saved numerical outputs, charts and Power BI snapshot are included in Git. The university report and presentation remain local under the existing ignore rules. They are optional supporting submissions, not prerequisites for reproducing the public analysis.
