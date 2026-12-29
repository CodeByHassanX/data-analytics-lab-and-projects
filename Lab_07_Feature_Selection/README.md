# Lab 07 | Feature Selection

Compare forward selection and backward elimination for a regression problem with a held-out evaluation.

## Files

| File | Purpose |
| --- | --- |
| [Lab07_Feature_Selection.ipynb](Lab07_Feature_Selection.ipynb) | Main notebook with saved outputs. |
| [results/model_comparison.csv](results/model_comparison.csv) | Full-model and selected-model test and cross-validation metrics. |

## Analysis workflow

1. Use the built-in scikit-learn diabetes dataset with 442 observations and ten predictors.
2. Add candidate predictors with forward OLS selection at a 0.05 significance threshold.
3. Remove weak predictors through backward elimination.
4. Compare test R-squared and RMSE; repeat selection within each cross-validation training fold.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

Generated comparison tables are written to `results/`.

## Reading the results

Inspect selection traces, the OLS summary, progress plot and comparison CSV. Test observations are withheld from selection. Results describe this benchmark split and are not clinical claims.
