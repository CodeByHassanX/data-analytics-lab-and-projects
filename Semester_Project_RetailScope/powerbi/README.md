# Power BI verification

Open RetailScope.pbix in Power BI Desktop. The file contains Executive overview, Pricing and products, and Markets and fulfillment.

## Measures and model

The report uses the imported Orders snapshot. Executive overview has year, customer segment, shipping mode and region slicers. The headline measure cards bind to Total Sales, Total Profit, Profit Margin and Order Volume. The reconciliation checks row count separately and verifies weighted profit margin against total reported profit divided by total sales. The workbook returns and historical RFM analyses are documented in the Python notebooks.

## Repeat the checks

In DAX Query View, paste the queries from RetailScope_reconciliation.dax. Compare the portfolio row with business_kpis.csv and the band breakdown with discount_bands.csv under python/analysis_output. The verified stored model matches 9,994 lines, 5,009 orders, $2,297,200.86 sales, $286,397.02 reported profit and 12.4672% weighted margin. It also matches all nine populated discount bands.

The PBIX has no separate Customers or Returns page. Dashboard captures are embedded in the final DOCX report and the presentation. Full interactive slicer, drill-down and refreshed-source testing remains pending. The audit did not overwrite the working PBIX snapshot.
