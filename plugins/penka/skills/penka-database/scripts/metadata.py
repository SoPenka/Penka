"""Aggregate metadata from an existing approved least-privilege connection. No DSN logging."""
from contextlib import closing

def relational(connection,engine):
    conditions={'postgres':'table_schema=current_schema()', 'mysql':'table_schema=database()'}
    scope=conditions[engine]
    with closing(connection.cursor()) as cursor:
        def count(sql):
            cursor.execute(sql)
            return int(cursor.fetchone()[0])
        return {
            'tables': count("SELECT count(*) FROM information_schema.tables WHERE table_type='BASE TABLE' AND "+scope),
            'foreign_keys':count("SELECT count(*) FROM information_schema.table_constraints WHERE constraint_type='FOREIGN KEY' AND "+scope),
            'missing_pk': count("SELECT count(*) FROM information_schema.tables t WHERE t.table_type='BASE TABLE' AND t."+scope+
                " AND NOT EXISTS (SELECT 1 FROM information_schema.table_constraints c WHERE c.table_schema=t.table_schema AND c.table_name=t.table_name AND c.constraint_type='PRIMARY KEY')")
        }

def mongo(database):
    with database.list_collections(filter={'type':'collection'},nameOnly=True,cursor={'batchSize':101}) as cursor:
        items=[]
        for entry in cursor:
            items.append(entry['name'])
            if len(items)>100:break
    if len(items)>100:raise ValueError('scope too large')
    return {'collections':len(items),'indexes':sum(len(database[name].index_information()) for name in items)}

def redis(client):
    data=client.info('memory')
    return {key:data.get(key) for key in ('used_memory','maxmemory','mem_fragmentation_ratio')}

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--postgres-service',required=True,help='approved libpq service profile name')
    a=p.parse_args()
    import psycopg
    with psycopg.connect(service=a.postgres_service,sslmode='verify-full',connect_timeout=5) as conn:
        with conn.transaction():
            conn.execute('SET TRANSACTION READ ONLY')
            conn.execute("SET LOCAL statement_timeout = '5s'")
            print(json.dumps(relational(conn,'postgres')))
