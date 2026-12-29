# Lab 13 | Advanced Power BI and DAX

Create an interactive retail operations report using data preparation, a relational model, DAX measures and coordinated visual filters.

## Files

| File | Purpose |
| --- | --- |
| [Advanced Power BI Dashboard](Lab13_Advanced_Power_BI_Dashboard.pbix) | Main report with saved data and visuals. |
| [Practice Sales Data](data/Lab13_Practice_Sales_Data.xlsx) | Source workbook containing Orders, Supervisors and About sheets. |

## Analysis coverage

- Prepare order and supervisor data in Power Query.
- Calculate sales, order counts, profit and profit ratio using DAX.
- Compare supervisor profit against a 30% margin benchmark.
- Explore category, status, date and location trends.
- Filter the report using date, product category and supervisor controls.

## Open and refresh

Open the PBIX in Power BI Desktop. Review **Transform data > Data source settings > Current File** and update workbook references to `data/Lab13_Practice_Sales_Data.xlsx` if they still point to the original location. Apply the changes and refresh before saving.

Use the slicers to inspect the saved report, then clear selections to restore the overall view. Saved-file integrity has been checked; a full source refresh and every visual interaction have not been re-certified after the folder move. Written and PDF submissions remain local in `report/` and are excluded from Git.
