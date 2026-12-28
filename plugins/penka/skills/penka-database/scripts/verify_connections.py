"""Read-only contract checks against synthetic databases populated by the test owner."""
import metadata

def check_sql(connection,engine):
    result=metadata.relational(connection,engine)
    if result!=dict(tables=2,foreign_keys=1,missing_pk=1):
        raise ValueError('Check fixture, schema scope and metadata permissions')
    return result

def check_mongo(database):
    result=metadata.mongo(database)
    if result!={'collections':2,'indexes':3}:
        raise ValueError('Check fixture and metadata permissions')
    return result

def check_redis(client):
    result=metadata.redis(client)
    if type(result['used_memory'])!=int or result['used_memory']<=0:
        raise ValueError('Expected positive used_memory')
    return result
