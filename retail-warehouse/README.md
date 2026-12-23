# Retail orders | SQL warehouse and sales analysis

**Which categories drove the 2022 decline?** Order value fell by 336,466 versus 2021. CPUs alone fell by 470,600 and monitors by 285,545. Growth in graphics cards (+232,050) and SSDs (+157,300) offset part of the loss. I would check unit volume and average selling price separately before recommending a discount.

[Category results](annual.csv) · [Year-over-year SQL](analysis.sql) · [Load logic](load.sql)

### Run locally

Use Python 3.10+ with SQLite 3.25+ in this directory. No packages or database server are needed.

```sh
python pipeline.py
python test_pipeline.py
```

The first command builds retail.db, monthly.csv and annual.csv. The tests run independently. The initial load contains **5,095 orders** worth **99,298,043** in source currency units. These figures cover all order statuses, so they measure order value rather than recognised revenue.

### How the model handles corrections

| Layer | Grain and purpose |
| --- | --- |
| bronze | One raw row per batch and line number for tracing input errors |
| silver | Temporary validated rows with standardised categories. Invalid records go to rejected |
| fact_order | One current record per order ID, linked to date, category and state dimensions |
| gold_monthly | One row per month, category and state. Margin uses aggregate amounts |

Run `python pipeline.py corrections.csv` with the same headers as orders.csv and a new filename. Reuse the order ID to correct a row. The last valid row for an ID wins within a batch. Replaying an unchanged file is safe. Changing a file under an existing batch name raises an error. A failed load rolls back.

**Trade-off.** Arrival order determines which correction wins. A production feed would need source timestamps to detect stale updates and an explicit rule for deletions.

### Data source

[Original sales workbook](https://github.com/ansh-1111/Sales-Dashboard-PowerBI/blob/main/Complete_Techno_Sales_Data-2.xlsx). This extract drops 15 blank rows, uses sequential IDs specific to this snapshot and retains only order date, category, state, units, amount and cost alongside the ID. Use the supplied IDs for subsequent batches.
