# Lab 03 | Missing and Mixed Data

Assess missingness and compare deletion and imputation strategies on a housing dataset.

## Files

| File | Purpose |
| --- | --- |
| [Lab03_Missing_and_Mixed_Data.ipynb](Lab03_Missing_and_Mixed_Data.ipynb) | Main notebook with saved outputs. |
| [data/Melbourne_housing.csv](data/Melbourne_housing.csv) | Housing records used for missing-value analysis. |

## Analysis workflow

1. Measure missing values by column and identify candidate fields for treatment.
2. Compare complete-case deletion with numeric mean imputation.
3. Inspect changes in sample size, mean and variance.
4. Compare categorical mode imputation with an explicit Missing category.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

## Reading the results

Compare the before-and-after statistics and category distributions. Imputation changes the observed distribution; the notebook demonstrates these trade-offs rather than a universal cleaning rule.
