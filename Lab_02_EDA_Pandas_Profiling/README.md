# Lab 02 | Exploratory Data Analysis and Profiling

Explore taxi trip characteristics and pricing using complementary statistical summaries and visual analysis.

## Files

| File | Purpose |
| --- | --- |
| [Lab02_EDA_Pandas_Profiling.ipynb](Lab02_EDA_Pandas_Profiling.ipynb) | Main notebook with saved outputs. |
| [data/taxi_trip_pricing.csv](data/taxi_trip_pricing.csv) | Input taxi trip dataset. |
| [report/Lab02_Taxi_Profiling_Report.html](report/Lab02_Taxi_Profiling_Report.html) | Saved interactive data profiling report. |

## Analysis workflow

1. Univariate frequency analysis, distributions and box plots.
2. Bivariate comparisons of trip distance and price.
3. Correlation analysis and a multivariate comparison involving five variables.
4. Automated profiling with ydata-profiling.

## Run the lab

Use Python 3.11+ and install the dependencies in the [repository setup guide](../README.md#setup). Open the notebook in JupyterLab or VS Code, select that environment, and run all cells in order. Set the working directory to this lab folder so relative paths resolve.

The final cell regenerates `report/Lab02_Taxi_Profiling_Report.html`. Profiling can take longer than the plotting cells.

## Reading the results

Inspect the notebook figures and open the saved HTML report in a browser. Correlations describe associations and do not establish causation.
