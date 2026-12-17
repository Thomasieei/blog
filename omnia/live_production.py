import subprocess,sys,hashlib,json
from pathlib import Path
from orchestrator import Orchestrator
from production_chain import verify
def run(root):
    root=Path(root).resolve()
    src=Path(__file__).resolve().parent
    o=Orchestrator(root)
    def command(args):
        subprocess.run(args,cwd=root,check=True,timeout=600)
    def render():
        command(["blender","-b","--python-exit-code","1","--python",str(src/"render_scene.py"),"--",str(root/"out")])
    def android():
        command(["bash",str(src/"build_android.sh")])
    def qa(): verify(root/"out")
    version=hashlib.sha256(b"".join((src/n).read_bytes() for n in ("render_scene.py","build_android.sh","production_chain.py","live_production.py"))).hexdigest()
    o.run("live:"+version,[("render",render,["out/scene.png","out/scene.blend"]),("android",android,["out/omnia-lab.apk"]),("qa",qa,["out/report.json","out/report.html"])])
if __name__=="__main__": run(sys.argv[1])
