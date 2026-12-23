"""Run with Python 3.10+ and SQLite 3.25+. No third-party dependencies."""
import sqlite3, csv, hashlib, io, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
def connect(path):
    db = sqlite3.connect(path)
    db.executescript((ROOT/'schema.sql').read_text())
    return db

def load(db, batch, data):
    digest = hashlib.sha256(data).hexdigest()
    old = db.execute('SELECT digest FROM batches WHERE batch=?',(batch,)).fetchone()
    if old:
        if old[0] != digest:
            raise ValueError('Batch already exists with different content')
        return 'already loaded'
    rows = csv.reader(io.StringIO(data.decode('utf-8-sig')))
    if next(rows,None) != 'id day category state units amount cost'.split():
        raise ValueError('Unexpected header')
    with db:
        db.execute('INSERT INTO batches(batch,digest) VALUES (?,?)',(batch,digest))
        db.executemany('INSERT INTO bronze VALUES (?,?,?,?,?,?,?,?,?)',
                       ((batch,i,*row) for i,row in enumerate(rows,1)))
        # executescript commits pending work. Execute individual statements instead.
        statement = ''
        for line in (ROOT/'load.sql').read_text().splitlines(True):
            statement += line
            if sqlite3.complete_statement(statement):
                db.execute(statement,{'batch':batch})
                statement = ''
        if statement.strip():
            raise ValueError('Incomplete SQL statement')
        raw,good,bad = db.execute('''SELECT (SELECT count(*) FROM bronze WHERE batch=?),
          (SELECT count(*) FROM silver),(SELECT count(*) FROM rejected WHERE batch=?)''',(batch,batch)).fetchone()
        if raw != good+bad or db.execute('SELECT count(*) FROM fact_order WHERE batch=?',(batch,)).fetchone()[0]!=good:
            raise ValueError('Row reconciliation failed')
        totals = db.execute('SELECT count(*),sum(amount) FROM fact_order').fetchone()
        report = db.execute('SELECT coalesce(sum(orders),0),sum(sales) FROM gold_monthly').fetchone()
        if totals!=report:
            raise ValueError('Report totals do not match')
    return raw,good,bad

if __name__=='__main__':
    db=connect(ROOT/'retail.db')
    for path in [ROOT/'orders.csv', *map(Path,sys.argv[1:])]:
        print(path.name,load(db,path.name,path.read_bytes()))
    for filename,sql in [('monthly','SELECT * FROM gold_monthly ORDER BY 1,2,3'),
                         ('annual',(ROOT/'analysis.sql').read_text())]:
        cur=db.execute(sql)
        with (ROOT/(filename+'.csv')).open('w',newline='') as out:
            writer=csv.writer(out)
            writer.writerow([col[0] for col in cur.description])
            writer.writerows(cur)
    db.close()
