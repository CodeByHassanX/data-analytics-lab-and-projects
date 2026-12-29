# Lab 04 | Categorical and Date-Time Encoding

Convert mixed fields, date strings and categorical attributes into structured analytical features.

## Files

| File | Purpose |
| --- | --- |
| [Lab04_Categorical_DateTime_Encoding.ipynb](Lab04_Categorical_DateTime_Encoding.ipynb) | Main notebook with saved outputs. |
| [data/raw_data.csv](data/raw_data.csv) | Mixed numeric and categorical fields. |
| [data/date_time_data.csv](data/date_time_data.csv) | Date-time parsing examples. |
| [data/categorical_data.csv](data/categorical_data.csv) | Categorical encoding examples. |

## Analysis workflow

1. Separate numeric and categorical content in mixed columns.
2. Parse date-time values and extract year, month, day, weekday and hour.
3. Apply ordinal encoding using Pandas and scikit-learn.
4. Compare label encoding with one-hot encoding.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

## Reading the results

Check the cleaned fields, extracted date components and encoded matrices. Ordinal encoding assumes meaningful order; label codes alone do not create that order.
