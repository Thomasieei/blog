import hashlib,json
from pathlib import Path
from core import Memory
class Orchestrator:
    def __init__(self,root):
        self.root=Path(root).resolve()
        self.root.mkdir(parents=True,exist_ok=True)
        self.memory=Memory(str(self.root/"state.db"))
    def digest(self,names):
        result={}
        for name in names:
            p=(self.root/name).resolve()
            if not p.is_relative_to(self.root) or not p.is_file(): raise ValueError("missing or unsafe output: "+name)
            result[name]=hashlib.sha256(p.read_bytes()).hexdigest()
        return result
    def run(self,mission,steps):
        invalid=False
        for name,action,outputs in steps:
            key=json.dumps([mission,name])
            old=self.memory.get(key)
            if not invalid and old and old.get("status")=="done":
                try:
                    if self.digest(outputs)==old["hashes"]: continue
                except ValueError: pass
            invalid=True
            self.memory.put(key,{"status":"running"})
            try:
                action()
                hashes=self.digest(outputs)
            except Exception as e:
                self.memory.put(key,{"status":"failed","error":str(e)})
                raise
            self.memory.put(key,{"status":"done","hashes":hashes})
