# Lab 05 | Outlier Analysis

Identify unusual observations, examine distribution shape and compare outlier treatment methods.

## Files

| File | Purpose |
| --- | --- |
| [Lab05_Outlier_Analysis.ipynb](Lab05_Outlier_Analysis.ipynb) | Main notebook with saved outputs. |
| [data/Delivery_Logistics.csv](data/Delivery_Logistics.csv) | Primary delivery and logistics dataset. |
| [data/StudentsPerformance.csv](data/StudentsPerformance.csv) | Additional supplied dataset; the main analysis uses delivery records. |

## Analysis workflow

1. Inspect distributions and skewness of distance, package weight and delivery cost.
2. Detect potential outliers using standard z-scores and IQR bounds.
3. Compare original values with capped values, including a no-change case.
4. Use a median absolute deviation approach and a separately labelled simulated right-skewed example.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

## Reading the results

Review detection counts and distribution changes before interpreting treatment. The lognormal cost sample is simulated and is kept separate from the supplied delivery data.
