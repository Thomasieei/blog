import shutil,sys,time,json
from pathlib import Path
from orchestrator import Orchestrator
from production_chain import verify
def run(source,target):
    source,target=Path(source).resolve(),Path(target).resolve()
    o=Orchestrator(target)
    mission="production:"+str(source)+":"+json.dumps({n:__import__("hashlib").sha256((source/n).read_bytes()).hexdigest() for n in ("scene.png","omnia-lab.apk")},sort_keys=True)
    calls=[]
    def copy(n):
        calls.append(n)
        shutil.copyfile(source/n,target/n)
    def qa():
        calls.append("qa")
        verify(target)
    start=time.perf_counter()
    o.run(mission,[("blender",lambda:copy("scene.png"),["scene.png"]),("android",lambda:copy("omnia-lab.apk"),["omnia-lab.apk"]),("browser",qa,["report.json","report.html"])])
    return {"seconds":time.perf_counter()-start,"executed":calls}
if __name__=="__main__":
    a=run(*sys.argv[1:]); b=run(*sys.argv[1:])
    assert a["executed"]==["scene.png","omnia-lab.apk","qa"] and b["executed"]==[]
    print(json.dumps({"first":a,"resume":b}))
    p=Path(sys.argv[2])/"omnia-lab.apk"
    p.write_bytes(b"corrupt")
    c=run(*sys.argv[1:])
    assert c["executed"]==["omnia-lab.apk","qa"]
    print(json.dumps({"repair":c}))
