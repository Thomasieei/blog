import sqlite3,json
class Conflict(Exception): pass
class Sync:
    def __init__(self,path,remote):
        self.db=sqlite3.connect(path); self.remote=remote
        self.db.execute('create table if not exists sync_notes (key text primary key, value text, revision integer, dirty integer)')
    def put(self,key,value):
        with self.db:
            self.db.execute('insert into sync_notes values (?,?,0,1) on conflict(key) do update set value=excluded.value,dirty=1',(key,json.dumps(value)))
    def get(self,key):
        row=self.db.execute('select value from sync_notes where key=?',(key,)).fetchone(); return json.loads(row[0]) if row else None
    def sync(self,key):
        row=self.db.execute('select value,revision,dirty from sync_notes where key=?',(key,)).fetchone()
        if row and row[2]:
            value=json.loads(row[0]); revision=self.remote.cas(key,value,row[1])
            if revision is None: raise Conflict(key)
        else:
            result=self.remote.get(key)
            if result is None: return None
            value,revision=result
        with self.db: self.db.execute('insert or replace into sync_notes values (?,?,?,0)',(key,json.dumps(value),revision))
        return revision
class Postgres:
    def __init__(self,connection): self.connection=connection
    def get(self,key):
        with self.connection.transaction():
            return self.connection.execute('select value,revision from omnia_private.memory where key=%s',(key,)).fetchone()
    def cas(self,key,value,revision):
        with self.connection.transaction():
            if revision==0:
                row=self.connection.execute('insert into omnia_private.memory(key,value) values (%s,%s::jsonb) on conflict do nothing returning revision',(key,json.dumps(value))).fetchone()
            else:
                row=self.connection.execute('update omnia_private.memory set value=%s::jsonb,revision=revision+1,updated_at=now() where key=%s and revision=%s returning revision',(json.dumps(value),key,revision)).fetchone()
            return row[0] if row else None
