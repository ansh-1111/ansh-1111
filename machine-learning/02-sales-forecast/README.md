# Monthly sales forecasting | Python and retail BI

**Created 24 December 2026** · Anshul Pundhir · Python and scikit-learn

Does a random forest improve next-month forecasts compared with simple historical rules?

![Walk-forward results](forecast.png)

**Recommendation for this sample:** use last year's same-month value as the benchmark. Its 16.72% weighted absolute percentage error beat the forest's 20.14% across 156 category-months. A single year of testing cannot establish that this will hold in a new sales environment.

[Notebook](analysis.ipynb) · [Python script](run.py) · [Tableau data](backtest.csv) · [Results](metrics.csv)

## Data and reproduction
[Public Power BI sample workbook](https://github.com/ansh-1111/Sales-Dashboard-PowerBI/blob/main/Complete_Techno_Sales_Data-2.xlsx). The bundled extract sums Total_Sales by category and month across all statuses. It excludes customer details. The original workbook is optional. To regenerate the aggregate run:

    python prepare.py Complete_Techno_Sales_Data-2.xlsx

## Tableau exercise
Plot SUM(sales), SUM(lag12) and SUM(forest) by month. Add a category filter. For the forest's error use SUM(ABS([sales]-[forest])) / SUM([sales]) and format as a percentage. Repeat with lag12. Check which categories favour the forest before recommending one method for the entire catalogue.
