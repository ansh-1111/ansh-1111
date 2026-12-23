import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams.update({'figure.figsize': (9, 4), 'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.titleweight':'bold','axes.titlelocation':'left','font.size':11})
teal, navy = '#007E76', '#193655'

rng = np.random.default_rng(42)
n = 12000
d = pd.DataFrame({
 'booking_id':np.arange(n),
 'booked':pd.date_range('2023-01-01','2025-12-31',periods=n).normalize(),
 'lead_days':rng.integers(1,91,n), 'nights':rng.integers(1,9,n),
 'channel':rng.choice(['Direct','Agent','Corporate'],n),
 'flexible':rng.binomial(1,.6,n), 'repeat_guest':rng.binomial(1,.35,n)})
score = (-2.6 + .023*d.lead_days + .9*d.flexible - .8*d.repeat_guest
         + .55*(d.channel=='Agent') + .45*((d.nights>5)&(d.flexible==1)))
d['cancelled'] = rng.binomial(1,1/(1+np.exp(-score)))
print(d.groupby('channel').cancelled.agg(['size','mean']).round(3))

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, brier_score_loss

train = d[d.booked < '2025-04-01'].copy()
test = d[d.booked >= '2025-07-01'].copy()
assert train.booked.max()+pd.Timedelta(days=90)<test.booked.min()
features = ['channel','lead_days','nights','flexible','repeat_guest']
prep = ColumnTransformer([('channel',OneHotEncoder(handle_unknown='ignore'),['channel']),
                          ('numeric',StandardScaler(),features[1:])])
model = make_pipeline(prep,LogisticRegression())
model.fit(train[features],train.cancelled)
test['probability'] = model.predict_proba(test[features])[:,1]
print('Train and test rows:',len(train),len(test))

test['month'] = test.booked.dt.strftime('%Y-%m')
groups = test.groupby('month')
test['selected'] = groups.probability.rank(ascending=False,method='first') <= np.floor(.20*groups.probability.transform('size'))
picked = test[test.selected]
base = np.average(groups.cancelled.mean(),weights=groups.selected.sum())
lift = picked.cancelled.mean()/base
auc = roc_auc_score(test.cancelled,test.probability)
print(f'AUC {auc:.3f} | Selected {len(picked)} | Lift {lift:.2f}x')
print(f'Expected random precision {base:.1%} | Model precision {picked.cancelled.mean():.1%}')
print(f'Share of all cancellations in shortlist {picked.cancelled.sum()/test.cancelled.sum():.1%}')
print('Brier score, baseline then model:',[round(brier_score_loss(test.cancelled,p),3)
      for p in [np.full(len(test),train.cancelled.mean()),test.probability]])
test.to_csv('booking_scores.csv',index=False,float_format='%.6f')

from matplotlib.ticker import PercentFormatter
fig, ax = plt.subplots()
ax.bar(['Random selection (expected)','Model shortlist'],[base,picked.cancelled.mean()],color=[navy,teal],width=.5)
ax.set_title('Cancellation rate among selected bookings  |  Simulated data',pad=16)
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.set_ylim(0,.8)
for bar in ax.patches:
    ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+.02,f'{bar.get_height():.1%}',ha='center')
plt.tight_layout()
plt.savefig('shortlist.png',dpi=150)
plt.show()
