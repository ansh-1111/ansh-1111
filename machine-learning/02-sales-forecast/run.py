import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams.update({'figure.figsize': (9, 4), 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.titleweight':'bold','axes.titlelocation':'left','font.size':11})
teal, navy = '#007E76', '#193655'

d = pd.read_csv('monthly_sales.csv',parse_dates=['month']).sort_values(['category','month'])
assert not d.duplicated(['category','month']).any()
assert d.groupby('category').size().eq(36).all()
print(d.month.min(),d.month.max(),d.category.nunique(),'categories')
print(d.head())

g = d.groupby('category').sales
for lag in [1,2,3,12]:
    d[f'lag{lag}'] = g.shift(lag)
d['prior3'] = g.transform(lambda x:x.shift().rolling(3).mean())
d['month_number'] = d.month.dt.month
d = d.dropna().copy()
features = ['category','lag1','lag2','lag3','lag12','prior3','month_number']

from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import RandomForestRegressor
parts = []
for month in pd.date_range('2022-01-01','2022-12-01',freq='MS'):
    train = d[d.month<month]
    test = d[d.month==month].copy()
    assert train.month.max()<test.month.min()
    encode = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'),['category'])],remainder='passthrough')
    model = make_pipeline(encode,RandomForestRegressor(n_estimators=100,min_samples_leaf=4,random_state=42))
    model.fit(train[features],train.sales)
    test['forest'] = model.predict(test[features])
    parts.append(test)
result = pd.concat(parts)
assert len(result)==156
result[['month','category','sales','lag1','prior3','lag12','forest']].to_csv('backtest.csv',index=False,float_format='%.2f')

methods = ['lag1','prior3','lag12','forest']
err = result[methods].sub(result.sales,axis=0).abs()
summary = pd.DataFrame({'MAE':err.mean(),'WAPE':err.sum()/result.sales.sum()}).sort_values('WAPE')
print(summary.round(4))
print('Lowest error in this backtest:',summary.index[0])
summary.to_csv('metrics.csv')
fig,ax=plt.subplots()
names={'prior3':'Three-month mean','lag1':'Previous month','lag12':'Same month last year','forest':'Random forest'}
ax.barh([names[x] for x in summary.index],summary.WAPE,color=[teal,navy,navy,navy])
ax.invert_yaxis()
ax.set_title('Forecast error by method  |  2022 backtest',pad=15)
ax.set_xlabel('Weighted absolute percentage error (lower is better)')
from matplotlib.ticker import PercentFormatter
ax.xaxis.set_major_formatter(PercentFormatter(1))
ax.set_xlim(0,summary.WAPE.max()*1.2)
for i,v in enumerate(summary.WAPE): ax.text(v+.006,i,f'{v:.1%}',va='center')
plt.tight_layout()
plt.savefig('forecast.png',dpi=150)
plt.show()
