"""Reconcile two trusted CSV/XLSX tables without logging cell values."""
import argparse,csv,json
from pathlib import Path
from decimal import Decimal
def rows(path,sheet):
    if path.suffix.lower()=='.xlsx':
        import openpyxl
        book=openpyxl.load_workbook(path,read_only=True,data_only=False,keep_links=False)
        try:
            tab=book[sheet] if sheet else book.active
            for row in tab.rows:
                if any(c.data_type in ('f','e') for c in row):
                    raise ValueError('formula or error found, export verified values first')
                yield ['' if c.value is None else str(c.value) for c in row]
        finally: book.close()
    else:
        with path.open(encoding='utf-8-sig',newline='') as f: yield from csv.reader(f,strict=True)

def table(path,key,sheet,amount):
    stream=rows(path,sheet)
    header=next(stream,[])
    if not all(header) or len(set(header))!=len(header) or key not in header or (amount and amount not in header):
        raise ValueError('invalid headers')
    data={}
    total=Decimal(0)
    for i,line in enumerate(stream,2):
        if i>100001 or len(line)!=len(header): raise ValueError(f'limit or width at row {i}')
        record=dict(zip(header,line))
        identifier=record[key]
        if not identifier.strip() or identifier in data: raise ValueError(f'missing or duplicate key at row {i}')
        if amount:
            number=Decimal(record[amount])
            if not number.is_finite() or number.as_tuple().exponent < -6 or number.adjusted()>15:
                raise ValueError(f'amount out of bounds at row {i}')
            total+=number
        data[identifier]=record
    return set(header),data,total

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path);p.add_argument('target',type=Path)
    p.add_argument('--key',required=True);p.add_argument('--amount')
    p.add_argument('--source-sheet');p.add_argument('--target-sheet')
    a=p.parse_args()
    h,x,s=table(a.source,a.key,a.source_sheet,a.amount)
    j,y,t=table(a.target,a.key,a.target_sheet,a.amount)
    diff=dict(schema_changed=h!=j,missing=len(x.keys()-y.keys()),added=len(y.keys()-x.keys()),
              changed=sum(x[k]!=y[k] for k in x.keys()&y.keys()),totals_match=s==t if a.amount else None)
    print(json.dumps(dict(source=len(x),target=len(y),**diff)))
    raise SystemExit(int(h!=j or x!=y))
