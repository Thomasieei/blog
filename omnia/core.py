import hashlib, json, sqlite3, subprocess, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

class Memory:
    def __init__(self,path):
        self.path=path
        with sqlite3.connect(path) as db:
            db.execute("CREATE TABLE IF NOT EXISTS notes (key TEXT PRIMARY KEY, value TEXT NOT NULL)")
    def put(self,key,value):
        with sqlite3.connect(self.path) as db:
            db.execute("INSERT OR REPLACE INTO notes VALUES (?,?)",(key,json.dumps(value)))
    def get(self,key):
        with sqlite3.connect(self.path) as db:
            row=db.execute("SELECT value FROM notes WHERE key=?",(key,)).fetchone()
        return json.loads(row[0]) if row else None

def bridge(root):
    root=Path(root)
    return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(root.rglob("*")) if p.is_file() and not p.is_symlink() and p.name!="manifest.json"}

def qa(root,manifest):
    if bridge(root)!=manifest: raise ValueError("Artifact integrity mismatch")

def execute(argv,cwd=None,timeout=120):
    return subprocess.run(argv,cwd=cwd,timeout=timeout,check=True,capture_output=True,text=True).stdout

def agents(tasks):
    # Deterministic workers, not autonomous LLM agents.
    with ThreadPoolExecutor(max_workers=3) as pool:
        return list(pool.map(lambda task: task(),tasks))

def build(project):
    return execute(["./gradlew","assembleDebug"],cwd=project,timeout=600)

def studio(script,output):
    return execute(["blender","-b","--python-exit-code","1","--python",str(script),"--",str(output)],timeout=600)
