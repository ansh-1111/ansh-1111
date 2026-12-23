# Retail Sales Performance | Power BI & DAX

**Anshul Pundhir · Created 24 December 2026**  
14 DAX measures · 4 executable DAX queries · 8 report visuals · 13 categories · 5,095 orders

[Measure reference](DAX/Measures.md) · [DAX queries](DAX/) · [Power BI project](SalesBridge.pbip) · [Model source](SalesBridge.SemanticModel/model.bim)

## What drove the sales decline?

Sales fell from **33,657,455 in 2021 to 33,320,989 in 2022**. CPU and monitor sales fell by a combined 756,145. The remaining categories contributed a net gain of 419,679, leaving an overall decline of **336,466 (1.00%)**.

![Calculated preview of the 2022 KPI, monthly trend and category analysis](preview.svg)

*This illustration uses independently calculated values. The editable report uses native Power BI visuals. Desktop rendering and DAX execution still need validation.*

**Next question:** Did the CPU decline come from lower volume or lower average selling price? Compare units sold with sales per unit before deciding whether to change prices or investigate availability.

## Explore the report

1. Download the repository as a ZIP and extract it. Keep both SalesBridge folders next to SalesBridge.pbip.
2. Open **SalesBridge.pbip** in Power BI Desktop with PBIP and PBIR support. Refresh to load the embedded sample. No external credentials or local data paths are needed.
3. Select one year. With no selection, measures use the latest year. Compare the monthly lines, category changes and ranked table. The first year has no prior-year baseline.
4. Open DAX Query View and run each linked query separately. Compare the results with the following independent checks.

| Query | DAX concepts | Expected check |
| --- | --- | --- |
| [Annual scorecard](DAX/01-annual.dax) | SUMMARIZECOLUMNS, CALCULATE, DIVIDE | 2022 gross sales value of 33,320,989 |
| [Category drivers](DAX/02-category-drivers.dax) | TREATAS, RANKX, ALLSELECTED, REMOVEFILTERS | CPU change of −470,600. Category shares sum to 100%. |
| [Monthly running total](DAX/03-monthly-ytd.dax) | VAR, FILTER, ALL | December YTD equals the full year. |
| [Reconciliation](DAX/04-reconcile.dax) | SUMX, VALUES, ROW | Sum of category changes minus total change equals zero. |

## DAX example

The prior-year measure replaces the year filter while retaining the current month and category. DIVIDE leaves growth blank when a valid baseline is unavailable.

```dax
Prior Sales =
VAR Y = [Focus Year] - 1
RETURN CALCULATE(SUM('Sales'[Amount]), 'Sales'[Year] = Y)
```

```dax
YoY Growth = DIVIDE([Sales Change], [Prior Sales])
```

## Data and checks

[Source workbook](https://github.com/ansh-1111/Sales-Dashboard-PowerBI/blob/main/Complete_Techno_Sales_Data-2.xlsx) · [Monthly extract](monthly_sales.csv) · [Validation script](verify.py)

The Power Query import contains a compressed copy of the monthly extract. Each row represents one category and month. The extract excludes 15 blank rows, standardizes the spelling of Motherboard, and fills missing category-month combinations with zero. All order statuses are included. Sales represent recorded order value, not recognized revenue.

Run `python verify.py` with pandas installed. It compares the embedded data with the CSV, verifies field references and checks the totals independently of the DAX engine.
