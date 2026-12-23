PRAGMA foreign_keys=ON;

-- Each delivery has a stable name. Raw rows are retained, including bad ones.
CREATE TABLE IF NOT EXISTS batches (
 batch TEXT PRIMARY KEY, digest TEXT NOT NULL, loaded_at TEXT DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS bronze (
 batch TEXT REFERENCES batches, seq INTEGER, id TEXT, day TEXT, category TEXT,
 state TEXT, units TEXT, amount TEXT, cost TEXT, PRIMARY KEY(batch,seq)
);
CREATE TABLE IF NOT EXISTS rejected (
 batch TEXT, seq INTEGER, reason TEXT NOT NULL, PRIMARY KEY(batch,seq),
 FOREIGN KEY(batch,seq) REFERENCES bronze
);
CREATE TABLE IF NOT EXISTS dim_date (
 day TEXT PRIMARY KEY, month_start TEXT, calendar_year INTEGER
);
CREATE TABLE IF NOT EXISTS dim_category (
 category_key INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL COLLATE NOCASE
);
CREATE TABLE IF NOT EXISTS dim_state (
 state_key INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL
);
-- Current snapshot: one accepted record per stable order id.
CREATE TABLE IF NOT EXISTS fact_order (
 id INTEGER PRIMARY KEY, day TEXT NOT NULL REFERENCES dim_date,
 category_key INTEGER NOT NULL REFERENCES dim_category,
 state_key INTEGER NOT NULL REFERENCES dim_state,
 units INTEGER NOT NULL CHECK(units>0), amount INTEGER NOT NULL CHECK(amount>=0),
 cost INTEGER NOT NULL CHECK(cost>=0), batch TEXT NOT NULL, seq INTEGER NOT NULL,
 FOREIGN KEY(batch,seq) REFERENCES bronze
);
CREATE INDEX IF NOT EXISTS ix_order_period ON fact_order(day, category_key);
CREATE VIEW IF NOT EXISTS gold_monthly AS
SELECT d.month_start, c.name AS category, s.code AS state,
 count(*) AS orders, sum(f.units) AS units, sum(f.amount) AS sales,
 sum(f.amount-f.cost) AS gross_profit,
 round(100.0*sum(f.amount-f.cost)/nullif(sum(f.amount),0),2) AS margin_pct
FROM fact_order f JOIN dim_date d USING(day)
JOIN dim_category c USING(category_key) JOIN dim_state s USING(state_key)
GROUP BY 1,2,3;
