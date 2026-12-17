"""Run with OMNIA_DATABASE_URL supplied privately and psycopg installed."""
import os,tempfile,uuid
from pathlib import Path
from sync import Sync,Postgres,Conflict

def main():
    import psycopg
    dsn=os.environ["OMNIA_DATABASE_URL"]
    key="qa:sync:"+uuid.uuid4().hex
    with psycopg.connect(dsn,sslmode="verify-full",connect_timeout=10) as conn:
        remote=Postgres(conn)
        with tempfile.TemporaryDirectory() as d:
            a=Sync(Path(d)/"a.db",remote)
            b=Sync(Path(d)/"b.db",remote)
            try:
                a.put(key,42)
                assert a.sync(key)==1
                assert b.sync(key)==1 and b.get(key)==42
                a.put(key,43)
                assert a.sync(key)==2
                b.put(key,44)
                try: b.sync(key)
                except Conflict: pass
                else: raise AssertionError("conflict not rejected")
                assert b.get(key)==44 and remote.get(key)==(43,2)
                print("REAL_POSTGRES_SYNC_OK")
            finally:
                a.db.close()
                b.db.close()
                with conn.transaction():
                    conn.execute("delete from omnia_private.memory where key=%s",(key,))
if __name__=="__main__": main()
