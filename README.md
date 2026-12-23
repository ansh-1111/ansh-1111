![Anshul Pundhir | Business Intelligence | Tableau, SQL, Python | Tableau Next, Salesforce Data 360 and Semantic Modeling](https://raw.githubusercontent.com/ansh-1111/ansh-1111/main/assets/bi-portfolio.svg)

<p align="center">
<a href="https://public.tableau.com/app/profile/anshul.pundhir/vizzes"><b>Tableau Public</b></a> &nbsp; · &nbsp;
<a href="https://github.com/ansh-1111/HUL-sales-performance-dashboard#sql-checks"><b>SQL analysis</b></a> &nbsp; · &nbsp;
<a href="https://github.com/ansh-1111/Booking.com-booking-Analysis-EDA-using-Python/blob/main/Anshul___Hotel_Booking_Analysis.ipynb"><b>Python notebook</b></a> &nbsp; · &nbsp;
<a href="https://github.com/ansh-1111/Sales-Dashboard-PowerBI/blob/main/README.md"><b>Power BI demo</b></a> &nbsp; · &nbsp;
<a href="https://www.linkedin.com/in/anshul-analytics/"><b>LinkedIn</b></a>
</p>

## Tableau Developer & Data Analyst

I build dashboards for sales, finance and operations teams. I use **SQL** to reconcile data, **Tableau** to investigate performance and **Python** to explore customer behaviour. I start by asking what decision each metric should support.

## Tableau & SQL dashboards

<table>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/ansh-1111/HUL-sales-performance-dashboard">Tableau | HUL Sales Dashboard</a></h3>
<strong>SQL · Tableau Prep · Sales Analytics</strong>
<p><a href="https://github.com/ansh-1111/HUL-sales-performance-dashboard"><img src="https://raw.githubusercontent.com/ansh-1111/HUL-sales-performance-dashboard/main/Final%20Dashboard.png" alt="HUL sales, targets and product rankings" width="100%"></a></p>
<p>Which products are growing but missing target? Compare year-over-year sales, volume and target attainment by product.</p>
<a href="https://github.com/ansh-1111/HUL-sales-performance-dashboard/blob/main/HUL%20POC.twbx">Tableau workbook</a> · <a href="https://github.com/ansh-1111/HUL-sales-performance-dashboard#sql-checks">SQL checks</a>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/ansh-1111/Tableau-kpi-tracking-dashboard">Tableau | Executive KPI Dashboard</a></h3>
<strong>SQL · Excel · Executive Reporting</strong>
<p><a href="https://github.com/ansh-1111/Tableau-kpi-tracking-dashboard"><img src="https://raw.githubusercontent.com/ansh-1111/Tableau-kpi-tracking-dashboard/main/Dashboard%203.png" alt="Sales and profit trends with regional and product rankings" width="100%"></a></p>
<p>Sales rose while reported profit fell. Explore weekly trends, regional revenue and fulfilment, then check the underlying measures.</p>
<a href="https://github.com/ansh-1111/Tableau-kpi-tracking-dashboard/blob/main/Dashboard%203.png">Dashboard preview</a> · <a href="https://github.com/ansh-1111/Tableau-kpi-tracking-dashboard">Analysis</a>
</td>
</tr>
</table>

## Tableau Next & Salesforce Data 360

**Semantic modeling example · HUL sales data**

How should a dashboard count orders when a single order contains several products? The [SQL check](https://github.com/ansh-1111/HUL-sales-performance-dashboard#sql-checks) found **5,009 source rows**, **5,001 distinct rows** and **5,000 order IDs**. Keeping one row per order would lose a product line.

Here’s how I would model the public sample in Data 360 and Tableau Semantics.

| Layer | Design choice |
| --- | --- |
| Data Model Objects (DMOs) | Keep order lines at product level. Relate each line to its product and distributor, retaining unmatched rows for review. |
| Calculated Insights | Aggregate sales by distributor and month before comparing them with monthly targets. Count distinct orders separately from units sold. |
| Tableau Semantics | Define target attainment as total sales divided by total applicable targets. Include each distributor’s target once per month. |
| Tableau Next | Start with a distributor scorecard. Drill into product sales to investigate shortfalls without assigning distributor targets to individual products. |

## Python & Power BI projects

| Project | Analytical focus |
| --- | --- |
| [Python · Hotel Booking Analysis](https://github.com/ansh-1111/Booking.com-booking-Analysis-EDA-using-Python) | Explore seasonality, cancellations and length of stay across 119,390 records with pandas. |
| [Power BI · Sales Dashboard](https://github.com/ansh-1111/Sales-Dashboard-PowerBI) | Compare monthly sales by region and category with interactive slicers. |
| [Python · Netflix Recommendations](https://github.com/ansh-1111/NETFLIX_MOVIES_AND_TV_SHOWS_CLUSTERING) | Compare clusters of similar titles and use TF-IDF and cosine similarity to recommend related content. |
