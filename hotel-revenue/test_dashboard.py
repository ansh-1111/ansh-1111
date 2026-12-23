from playwright.sync_api import sync_playwright
from pathlib import Path
import csv, os
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'))
 p=b.new_page(viewport={'width':1250,'height':960});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto(Path(__file__).resolve().with_name('index.html').as_uri())
 print(p.locator('#note').inner_text(),errors)
 for i in ['-1','0','1','2','3','4']:
  p.select_option('#hotel',i)
  for mode in ['day','mtd','qtd','ytd']:
   p.select_option('#period',mode)
   for policy in ['full','net']:
    p.select_option('#policy',policy)
    assert p.locator('#body tr').count()==(5 if i=='-1' else 1)
    assert not any(x in p.locator('body').inner_text() for x in ['undefined','NaN','Infinity'])
 p.select_option('#hotel','-1')
 with p.expect_download() as dl:p.click('#export')
 rows=list(csv.DictReader(open(dl.value.path())))
 assert len(rows)==2680 and all(int(x['sold'])<=int(x['rooms'])-int(x['ooo']) for x in rows)
 p.set_viewport_size({'width':380,'height':780})
 assert p.evaluate('document.body.scrollWidth') <= 380
 assert not errors, errors
 print('PASS: 48 filter combinations, 2680 CSV rows and mobile layout')
