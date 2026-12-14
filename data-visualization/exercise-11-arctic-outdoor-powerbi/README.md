# Arctic Outdoor Sales – Power BI Dashboard

Exercise 11 of the **Data Visualization** course, Big Data Analytics (Arcada): clean a raw ERP order export in Excel and build an interactive Power BI report for the management of Arctic Outdoor Oy, a fictional outdoor-gear wholesaler in Tampere.

## Headline numbers (2024–2025)

| Revenue | Profit | Profit margin | Orders |
|---|---|---|---|
| €8.03M | €2.00M | 24.8% | 2,249 |

- **Seasonality:** Skiing peaks November–January and Cycling peaks May–July.
- **Margin trap:** Cycling brings 38.9% of revenue but only 25.0% of profit (15.9% margin), so margins drop to about 20–21% every summer.
- **Profit engine:** Clothing has a 41% margin and the biggest share of profit (31.7%).

## What's in the repo

| Path | What it is |
|---|---|
| `ArcticOutdoor_An_Truong.pbix` | The finished report (open in Power BI Desktop) |
| `ArcticOutdoor_An_Truong.pbip` + `.Report/` + `.SemanticModel/` | The same report as a Power BI Project (PBIR + TMDL, readable in git) |
| `data/ArcticOutdoor_Sales_RAW.xlsx` | Raw export (unchanged) |
| `data/ArcticOutdoor_Sales_CLEAN_An_Truong.xlsx` | Cleaned data: Excel table `Sales`, 17 columns, 2,249 rows |
| `scripts/clean.py` | The cleaning rules as a reproducible pandas script |
| `An_Truong_Answers.docx` | Answers to the tasks, plus the cleaning log |
| `assignment/` | The assignment brief (Windows and Mac versions) |

## Report pages

**Line** (revenue by month and category) · **Bar** (revenue by country, top 5 products by profit) · **Pie** (revenue by customer type) · **Donut** (profit vs. revenue by category) · **Combo** (revenue and profit margin by month) · **Dashboard** (4 KPI cards, slicers for Year, Country and Customer Type, all 5 charts; clicking a country bar filters the pie and the donut)

## Data cleaning

The data had title rows, two unused columns, a TOTAL row, 14 empty rows and 27 duplicate order lines. It also had leading spaces in customer names, 15 country spellings (FIN, Suomi, SWE, Norge …), 10 category spellings (Ski, Clothes, Cyling …), text dates, units such as "17 pcs" and prices such as "389€" stored as text, and blanks that meant 0 or "No". The full log is in the answer document.

Measures: `Profit Margin % = DIVIDE(SUM(Sales[Profit (EUR)]), SUM(Sales[Revenue (EUR)]))`, `Orders = COUNT(Sales[Order ID])`.

## Run it

Open the `.pbix` in Power BI Desktop. To refresh from the Excel file, point the `Sales` query at your copy of `data/ArcticOutdoor_Sales_CLEAN_An_Truong.xlsx` (Transform data → Data source settings).
