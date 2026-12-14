# Finland's Trade Turned West – Interactive Dashboard, 2015–2025

Final project for the **Data Visualization** course, Big Data Analytics (Arcada).

How did Finland's trade in goods change after Russia's full-scale invasion of Ukraine in February 2022? The dashboard looks at how fast Russia dropped out, which countries replaced it, and whether Finland now depends on fewer or more partners.

## Findings (2021 = last full pre-war year, 2025 = latest year)

1. **Russia almost disappeared.** Imports from Russia fell from €8.6 bn (11.8% of imports) to €0.87 bn (1.2%), a 90% drop. Exports to Russia fell from 5.4% to 0.4% of exports.
2. **The volume was replaced, not lost.** Total imports still rose, from €72.9 bn to €75.8 bn.
3. **Norway and the US filled the gap.** Imports from Norway grew from €1.7 bn to €5.3 bn (2.3% → 7.0%), about three-quarters of it crude oil. The US grew from €2.3 bn to €4.1 bn (LNG, crude oil, coal).
4. **No new dependency.** Partner concentration stayed low: the import HHI was 690 in 2021 and 601 in 2025, both well below 1,500.
5. **One exception:** Russia still supplied 69% of Finland's nickel-ore imports in 2025 (86% in 2021).

## Dashboard

| Section | Chart |
|---|---|
| Headline numbers | KPI tiles, 2021 vs 2025 |
| The break | Monthly trade with Russia, Norway, Sweden and the US (3-month rolling average, Feb 2022 marker, imports/exports toggle) |
| New partner ranking | Slope chart of import-partner rank, 2021 → 2025 |
| Product by product | 100% stacked bars: supplier mix of 9 strategic goods (oil, gas, electricity, coal, nickel ore …) |
| Map | Animated choropleth of import share by country, 2015–2025 |
| Dependency | Russia's share of trade and the HHI concentration index |

## What's in the folder

| Path | What it is |
|---|---|
| `Finland_Trade_Dashboard.ipynb` | The notebook: data, indicators, all charts and the one-page dashboard (runs in Colab or Jupyter, no uploads needed) |
| `dashboard.html` | Standalone dashboard; open in any browser |
| `data/` | Tidy CSV extracts: yearly trade by partner, monthly trade with main partners, key-product imports by supplier |
| `finland_trade_uljas_snapshot.csv`, `api.csv` | Raw downloads from the Uljas database |
| `powerbi/` | Power BI version of the dashboard (`.pbix`), its Excel data and colour theme |

## Data

Finnish Customs (Tulli), **Uljas** foreign-trade statistics, file `ULJAS_SITC2`. Values in current euros; imports by country of origin, exports by country of destination. Retrieved 9 Dec 2026.

**Limitations:** values are not price-adjusted (the 2022 energy-price spike inflates every supplier, so the dashboard focuses on shares); goods re-exported through a third country appear under that country; partners below 0.1% of trade in every year are left out; 2025 figures may still be revised.

## Tools

Python, pandas, Plotly, Power BI
