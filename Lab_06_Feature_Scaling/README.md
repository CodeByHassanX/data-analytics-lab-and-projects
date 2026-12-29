# Lab 06 | Feature Scaling

Compare scaling methods and observe how they change feature ranges and distributions.

## Files

| File | Purpose |
| --- | --- |
| [Lab06_Feature_Scaling.ipynb](Lab06_Feature_Scaling.ipynb) | Main notebook with saved outputs. |
| [data/SuperMarket Analysis.csv](data/SuperMarket%20Analysis.csv) | Supermarket data used for numerical scaling examples. |

## Analysis workflow

1. Implement manual Min-Max scaling and compare an example with scikit-learn.
2. Handle constant columns without dividing by zero.
3. Apply mean normalization, maximum absolute scaling and robust scaling.
4. Visualize numerical features before and after transformation.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

## Reading the results

Compare ranges and before-and-after plots. Scaling changes numerical representation; it does not establish that a feature is predictive. In a predictive workflow, fit the scaler on training data only.
