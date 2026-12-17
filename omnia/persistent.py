import sqlite3,json
from pathlib import Path
class PersistentMemory:
    def __init__(self,path):
        self.path=Path(path).expanduser().resolve()
        self.path.parent.mkdir(parents=True,exist_ok=True)
        with sqlite3.connect(self.path) as db:
            db.execute('CREATE TABLE IF NOT EXISTS notes (key TEXT PRIMARY KEY,value TEXT NOT NULL)')
    def put(self,key,value):
        with sqlite3.connect(self.path) as db:
            db.execute('INSERT OR REPLACE INTO notes VALUES (?,?)',(key,json.dumps(value,ensure_ascii=False)))
    def get(self,key):
        with sqlite3.connect(self.path) as db:
            row=db.execute('SELECT value FROM notes WHERE key=?',(key,)).fetchone()
        return json.loads(row[0]) if row else None
    def search(self,term,limit=20):
        with sqlite3.connect(self.path) as db:
            return [(k,json.loads(v)) for k,v in db.execute('SELECT key,value FROM notes WHERE instr(lower(key || value),lower(?))>0 ORDER BY key LIMIT ?',(term,max(0,min(limit,100))))]
