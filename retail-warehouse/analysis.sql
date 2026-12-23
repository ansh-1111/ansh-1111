-- Compare the same category one calendar year apart, even when months are missing.
WITH annual AS (
 SELECT substr(month_start,1,4) AS yr,category,sum(sales) AS revenue
 FROM gold_monthly GROUP BY 1,2
), changes AS (
 SELECT category,
 sum(CASE WHEN yr='2022' THEN revenue ELSE 0 END) AS current_sales,
 sum(CASE WHEN yr='2021' THEN revenue ELSE 0 END) AS prior_sales
 FROM annual WHERE yr IN ('2021','2022') GROUP BY category
)
SELECT *,current_sales-prior_sales AS change,
 dense_rank() OVER(ORDER BY current_sales DESC) AS sales_rank,
 round(100.0*current_sales/NULLIF(sum(current_sales) OVER(),0),2) AS share_pct
FROM changes ORDER BY change;
