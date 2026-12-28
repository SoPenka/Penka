"""Read-only aggregate check for the bundled Orders measures on an approved test dataset."""
import os,uuid,http.client,json,math,sys
QUERY='EVALUATE ROW("Orders", [Order Count], "Paid", [Paid Amount], "Share", [Paid Share])'
def check(result):
    if 'error' in result:raise ValueError('query error')
    answer,=result['results']
    if 'error' in answer:raise ValueError('dataset error')
    table,=answer['tables']
    if 'error' in table:raise ValueError('table error')
    row,=table['rows']
    return all(type(row.get(k)) in (float,int) and math.isclose(row[k],v,rel_tol=1e-10)
               for k,v in {'[Orders]':2,'[Paid]':30,'[Share]':0.30}.items())
def run(dataset,token):
    path='/v1.0/myorg/datasets/'+str(uuid.UUID(dataset))+'/executeQueries'
    body=json.dumps({'queries':[{'query':QUERY}],'serializerSettings':{'includeNulls':True}})
    conn=http.client.HTTPSConnection('api.powerbi.com',timeout=15)
    try:
        conn.request('POST',path,body,{'Authorization':'Bearer '+token,'Content-Type':'application/json'})
        r=conn.getresponse()
        if r.status!=200:raise ValueError('Power BI response '+str(r.status))
        return check(json.loads(r.read(65536)))
    finally:conn.close()

if __name__=='__main__':
    if len(sys.argv)!=2:sys.exit('Supply the approved test dataset UUID')
    try:passed=run(sys.argv[1],os.environ['PENKA_POWERBI_TOKEN'])
    except (OSError,ValueError,TypeError,KeyError,http.client.HTTPException):
        sys.exit('Unable to verify. Review access, response schema and test dataset configuration.')
    print('PASS' if passed else 'MISMATCH')
    sys.exit(int(not passed))
