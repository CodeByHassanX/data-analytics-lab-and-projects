# Expense Analysis | Complex Engineering Problem

Analyze a student expense ledger with Python and Excel, from data preparation to statistical interpretation and reporting.

## Data and scope

All ledger rows are explicitly **Estimated/modelled**. The dataset is an academic exercise, not a verified record of actual spending. The analysis covers category distributions, daily expenditure, one-off purchases and commuting relationships.

## Files

| File or folder | Purpose |
| --- | --- |
| [data/raw/my_expenses.csv](data/raw/my_expenses.csv) | Original modelled ledger. |
| [data/cleaned/](data/cleaned/) | Cleaned expense rows, daily totals and commute trips. |
| [code/ea_analysis.py](code/ea_analysis.py) | Main cleaning and analysis pipeline. |
| [code/validate_sampling.py](code/validate_sampling.py) | Supplementary finite-population sampling validation. |
| [results/](results/) | Statistical tables, figures and machine-readable results. |
| [Expense Analysis Dashboard.xlsx](Expense%20Analysis%20Dashboard.xlsx) | Excel dashboard and PivotTables. |
| [Sampling validation](SAMPLING_VALIDATION.md) | Interpretation of the small-sample hypothesis tests. |
| [Data quality log](report/data_quality_log.md) | Cleaning decisions and dataset limitations. |

## Analysis workflow

1. Validate fields, clean records and identify one-off expenses.
2. Summarize spending with descriptive statistics and category distributions.
3. Investigate normality, skewness and the effect of exceptional purchases.
4. Compare small samples with the observed daily-spending population.
5. Examine correlation and regression for the commuting examples.
6. Summarize the results in Excel and saved analytical figures.

## Reproduce the analysis

Install the packages in `requirements.txt`, then run these commands from this project folder:

```powershell
python code/ea_analysis.py data/raw/my_expenses.csv outputs
python code/validate_sampling.py
```

The main pipeline writes a fresh analysis under `outputs/`. The validation script reads the packaged cleaned data and existing results, then updates the validation CSV and figure in `results/`. The notebook in `code/` is a supplementary representation of the pipeline; its code cells do not contain saved execution counts.

The university Word submission, report-generation utilities and illustrated submission notebook remain local and are excluded from Git. They are not required to run the public analysis pipeline. Use this Markdown guide as the repository entry point.

## Interpretation limits

Three observations are too few to justify a normal-approximation test on strongly skewed spending. Read the [sampling validation](SAMPLING_VALIDATION.md) alongside the historical results. Failure to reject a mean difference does not prove that a sample is representative. Regression results describe this modelled dataset and do not establish causation or a personal financial forecast.
