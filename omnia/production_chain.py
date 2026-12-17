import hashlib,json,zipfile,struct
from pathlib import Path
from production_tools import production_tools
def verify(root):
    root=Path(root).resolve()
    scene=root/"scene.png"
    apk=root/"omnia-lab.apk"
    data=scene.read_bytes()
    if data[:8]!=bytes.fromhex("89504e470d0a1a0a") or struct.unpack(">II",data[16:24])!=(640,480): raise ValueError("invalid render")
    with zipfile.ZipFile(apk) as z:
        if z.testzip() or not {"AndroidManifest.xml","classes.dex"} <= set(z.namelist()): raise ValueError("invalid APK")
    report={p.name:{"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"bytes":p.stat().st_size} for p in (scene,apk)}
    (root/"report.json").write_text(json.dumps(report,indent=2))
    (root/"report.html").write_text("<title>OMNIA production verified</title><h1>2 artifacts verified</h1>")
    assert production_tools(root)["browser_title"]("report.html")=={"title":"OMNIA production verified"}
    return report
if __name__=="__main__":
    import sys
    print(json.dumps(verify(sys.argv[1])))
