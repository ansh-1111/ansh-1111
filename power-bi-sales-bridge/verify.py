import pandas as pd,json,base64,gzip,re
from pathlib import Path
from io import BytesIO
root=Path(__file__).resolve().parent
t=json.loads((root/'SalesBridge.SemanticModel/model.bim').read_text())['model']['tables'][0]
m=t['partitions'][0]['source']['expression'][1]
d=pd.read_csv(BytesIO(gzip.decompress(base64.b64decode(m.split('"')[1]))))
pd.testing.assert_frame_equal(d,pd.read_csv(root/'monthly_sales.csv'))
assert len(d)==468 and d.Orders.sum()==5095
names={x['name'] for x in t['measures']+t['columns']}
for f in list(root.glob('DAX/*.dax'))+[root/'DAX/Measures.md']:
 refs=set(re.findall(r'\[([^\]]+)\]',f.read_text()))
 assert not refs-names-{'Change'},refs-names
visuals=list(root.glob('**/visual.json'))
assert len(visuals)==8
for f in visuals:
 v=json.loads(f.read_text())['visual']
 for role in v['query']['queryState'].values():
  for field in role['projections']:assert field['queryRef'].split('.')[1] in names
c=d.pivot_table(index='Category',columns='Year',values='Amount',aggfunc='sum')
delta=(c[2022]-c[2021]).sort_values()
assert delta.sum()==-336466 and delta.CPU==-470600 and delta.Monitor==-285545
assert d[d.Year==2022].Amount.sum()==33320989
print('Model input, report field bindings and independent checks passed.')
print(delta)
