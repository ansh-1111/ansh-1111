import pandas as pd
from pathlib import Path
import sys
d = pd.read_excel(sys.argv[1],sheet_name='Sales_Data').dropna(how='all')
assert d.Order_Number.is_unique and d[['Category','Order_Date','Total_Sales']].notna().all().all()
d['category'] = d.Category.str.strip().replace({'MotherBoard':'Motherboard'})
d['month'] = pd.to_datetime(d.Order_Date).dt.to_period('M').dt.to_timestamp()
m = d.groupby(['month','category']).Total_Sales.sum().unstack(fill_value=0).stack().rename('sales').reset_index()
assert abs(m.sales.sum()-d.Total_Sales.sum())<.01
m.to_csv(Path(__file__).with_name('monthly_sales.csv'),index=False)
