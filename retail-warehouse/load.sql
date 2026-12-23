-- Run inside the same transaction as the raw insert. Latest valid row wins.
DROP TABLE IF EXISTS temp.checked;
CREATE TEMP TABLE checked AS
WITH validated AS (
 SELECT *, CASE
  WHEN id IS NULL OR id='' OR id GLOB '*[^0-9]*' OR cast(id AS INTEGER)<=0 OR length(id)>15 THEN 'invalid id'
  WHEN date(day,'+0 days') IS NULL OR date(day,'+0 days')<>day THEN 'invalid date'
  WHEN nullif(trim(category),'') IS NULL THEN 'missing category'
  WHEN state IS NULL OR upper(trim(state)) NOT GLOB '[A-Z][A-Z]' THEN 'invalid state'
  WHEN units IS NULL OR units='' OR units GLOB '*[^0-9]*' OR length(units)>8 OR cast(units AS INTEGER)<1 THEN 'invalid units'
  WHEN amount IS NULL OR amount='' OR amount GLOB '*[^0-9]*' OR length(amount)>12
    OR cost IS NULL OR cost='' OR cost GLOB '*[^0-9]*' OR length(cost)>12 THEN 'invalid value'
 END AS fault FROM bronze WHERE batch=:batch
), ranked AS (
 SELECT *, row_number() OVER (PARTITION BY cast(id AS INTEGER) ORDER BY fault IS NULL DESC, seq DESC) AS priority
 FROM validated
)
SELECT *, coalesce(fault, CASE WHEN priority>1 THEN 'superseded in batch' END) AS reason
FROM ranked;

INSERT INTO rejected SELECT batch,seq,reason FROM checked WHERE reason IS NOT NULL;
DROP TABLE IF EXISTS temp.silver;
CREATE TEMP TABLE silver AS
SELECT cast(id AS INTEGER) AS id, day,
 CASE WHEN lower(trim(category))='motherboard' THEN 'Motherboard' ELSE trim(category) END AS name,
 upper(trim(state)) AS code, cast(units AS INTEGER) AS units, cast(amount AS INTEGER) AS amount,
 cast(cost AS INTEGER) AS cost, batch,seq FROM checked WHERE reason IS NULL;

INSERT OR IGNORE INTO dim_date SELECT DISTINCT day,date(day,'start of month'),cast(substr(day,1,4) AS INTEGER) FROM silver;
INSERT OR IGNORE INTO dim_category(name) SELECT DISTINCT name FROM silver;
INSERT OR IGNORE INTO dim_state(code) SELECT DISTINCT code FROM silver;
INSERT INTO fact_order
SELECT v.id,v.day,c.category_key,s.state_key,v.units,v.amount,v.cost,v.batch,v.seq
FROM silver v JOIN dim_category c ON c.name=v.name JOIN dim_state s USING(code)
WHERE 1
ON CONFLICT(id) DO UPDATE SET day=excluded.day, category_key=excluded.category_key,
 state_key=excluded.state_key, units=excluded.units, amount=excluded.amount,
 cost=excluded.cost,batch=excluded.batch,seq=excluded.seq;
