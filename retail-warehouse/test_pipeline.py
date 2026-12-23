from pipeline import connect, load, ROOT
import sqlite3

db=connect(':memory:')
src=(ROOT/'orders.csv').read_bytes()
def totals():
    return db.execute('SELECT count(*),sum(amount),sum(cost) FROM fact_order').fetchone()
assert load(db,'base',src)==(5095,5095,0)
assert totals()==(5095,99298043,76383110)
assert db.execute('SELECT count(*) FROM dim_category').fetchone()[0]==13
assert load(db,'base',src)=='already loaded'
try:
    load(db,'base',src+b' ')
except ValueError:
    pass
else:
    raise AssertionError('Conflicting batch accepted')
delta=b"""id,day,category,state,units,amount,cost
1,2020-01-11,SSD,AP,1,8440,6500
1,2020-01-11,SSD,AP,1,8460,6500
1,2020-02-30,SSD,AP,1,500,6500
5096,2022-11-01,CPU,DL,1,100,80
5097,2022-11-01,CPU,DL,-1,100,80
"""
assert load(db,'delta',delta)==(5,2,3)
assert totals()==(5096,99298153,76383190)
assert db.execute('PRAGMA foreign_key_check').fetchall()==[]
try:
    load(db,'broken',delta+b'1,2\n')
except sqlite3.ProgrammingError:
    pass
else:
    raise AssertionError('Bad input should fail')
assert db.execute("SELECT count(*) FROM bronze WHERE batch='broken'").fetchone()[0]==0
print('PASS: totals, normalization, replay, conflict, correction, new order, quarantine, keys, rollback')
