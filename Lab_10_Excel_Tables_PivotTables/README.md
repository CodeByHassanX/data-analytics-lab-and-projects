# Lab 10 | Excel Tables and PivotTables

Summarize related datasets with structured tables, PivotTables, calculated fields, charts and slicers.

## Files

| File or folder | Purpose |
| --- | --- |
| [Lab10_Excel_Tables_PivotTables.xlsx](Lab10_Excel_Tables_PivotTables.xlsx) | Main workbook with source tables and completed analyses. |
| [data/](data/) | Product, region, sales and employee source CSVs. |

## Workbook guide

| Worksheet | Purpose |
| --- | --- |
| `task1` | Multi-table sales analysis. |
| `Task2_Completed` | Regional sales, calculated sale value, chart and conditional formatting. |
| `Task3_Completed` | Average salary and employee counts, with a connected Department slicer. |

The calculated sales value is **sum of Sales Amount / sum of Quantity**. Employee summaries filter Performance Score above 3.5, average salary by department and count hires by year. The Department slicer controls both completed employee PivotTables. Original working sheets are retained for comparison.

## Review the lab

Open the workbook in Microsoft Excel, inspect the completed sheets and use the Department slicer. Clear the slicer to return to the overall view. Refresh PivotTables after editing their source tables. The local `report/` folder contains the Excel PDF export and written submission; these are excluded from the public repository.

Excel is required to preserve native PivotTable and slicer behaviour. Python is not required.
