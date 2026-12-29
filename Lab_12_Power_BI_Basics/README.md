# Lab 12 | Power BI Basics

Build interactive reports that summarize restaurant spending and retail sales using Power BI Desktop.

## Reports and data

| File | Purpose |
| --- | --- |
| [Tips Analysis](Lab12_Task1_Tips_Analysis.pbix) | Clustered chart comparing total bills by gender and day. |
| [Universal Sales Dashboard](Lab12_Task2_Universal_Sales_Dashboard.pbix) | Retail KPIs, geographic analysis and native Smart Narrative. |
| [tips.csv](data/tips.csv) | Restaurant bills and tips dataset. |
| [Sample - Superstore.csv](data/Sample%20-%20Superstore.csv) | Retail order-line dataset. |
| [Smart Narrative screenshot](report/Lab12_Task2_AI_Smart_Narrative.png) | Genuine Power BI capture of the completed dashboard. |

## Dashboard coverage

The Universal Sales report includes total sales, profit and discount cards; regional sales share; a sub-category funnel; cities ranked by largest single sale; a country map; and a generated Smart Narrative. The creator credit is retained.

The regional sales analysis and global country map use separate tables. The country map uses an embedded country-level aggregate; it is not a geographic breakdown of the U.S. order-line CSV.

## Open and refresh

1. Open a PBIX in Power BI Desktop to view its imported snapshot.
2. Before refreshing, inspect **Transform data > Data source settings > Current File**.
3. Repoint file-based sources to the matching files under this lab's `data/` folder. Older saved queries may still reference the original Desktop location.
4. Apply the change, refresh and confirm that the visuals load before saving.

The stored dashboard was reviewed and exported; a successful refresh after the folder reorganisation has not been verified. PBIX files do not automatically resolve local CSV paths relative to a Git clone. Local PDF exports and the written submission are excluded from Git.
