from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
from dependencies import order
from orchestrator import Orchestrator
def run(root,mission,tasks,workers=2):
    if not 1<=workers<=8: raise ValueError("invalid worker count")
    o=Orchestrator(root)
    sequence=order({n:t[0] for n,t in tasks.items()})
    paths=[]
    for n in sequence:
        for output in tasks[n][2]:
            p=(o.root/output).resolve()
            if not p.is_relative_to(o.root) or p==o.root or p==o.root/"state.db": raise ValueError("unsafe output")
            if any(p==q or p in q.parents or q in p.parents for q in paths): raise ValueError("overlapping outputs")
            paths.append(p)
    done=set(); changed=set()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while len(done)<len(sequence):
            ready=[n for n in sequence if n not in done and set(tasks[n][0])<=done]
            futures={}
            for n in ready:
                deps,action,outputs=tasks[n]
                key=json.dumps([mission,n])
                old=o.memory.get(key)
                if old and old.get("status")=="done" and not set(deps)&changed:
                    try:
                        if o.digest(outputs)==old["hashes"]:
                            done.add(n); continue
                    except ValueError: pass
                o.memory.put(key,{"status":"running"})
                futures[n]=pool.submit(action)
            errors=[]
            for n,f in futures.items():
                key=json.dumps([mission,n])
                try:
                    f.result()
                    hashes=o.digest(tasks[n][2])
                    o.memory.put(key,{"status":"done","hashes":hashes})
                    changed.add(n); done.add(n)
                except Exception as e:
                    o.memory.put(key,{"status":"failed","error":str(e)})
                    errors.append(e)
            if errors: raise errors[0]
    return changed
