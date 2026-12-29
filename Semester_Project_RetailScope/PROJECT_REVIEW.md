# RetailScope verification

The supplied project contains the original workbook, five executed notebooks, regenerated analysis CSVs and charts, an embedded-data three-page PBIX, final DOCX report and 13-slide presentation. requirements.txt now declares the notebook dependencies.

The SHA-256 of powerbi/RetailScope.pbix matches powerbi/verified_kpi_snapshot.csv. Stored Python/SQLite reconciliation checks pass, and the saved snapshot agrees for 9,994 order lines, 5,009 orders, sales, profit and weighted margin. These are stored validation results, not a fresh live interaction test.

Run python/run_notebooks.py after installing requirements.txt to regenerate the full analysis. Full slicer interactions, drill-through and refreshed-source behavior have not been certified in this completion pass. Customer and returns analysis are in the notebooks; the PBIX has three pages, not four.
