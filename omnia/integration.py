import json, importlib.util, shutil, subprocess
from pathlib import Path
from core import Memory, bridge, qa, execute

TOOLS = {
 "Playwright":("module","playwright"),"Chromium":("browser","playwright"),
 "LangGraph":("module","langgraph"),"Qdrant":("module","qdrant_client"),
 "Mem0":("module","mem0"),"Browser Use":("module","browser_use"),
 "Open Interpreter":("module","interpreter"),"MCP SDK":("module","mcp"),
 "OpenHands SDK":("module","openhands.sdk"),"SWE-agent":("module","sweagent"),
 "Android SDK":("command","adb"),"Appium":("command","appium"),
 "Godot":("command","godot"),"Blender":("command","blender"),
 "llama.cpp":("command","llama-cli"),"Remotion":("command","remotion"),
 "ComfyUI":("script","COMFY_MAIN")
}
def probe(name):
    import os
    kind,target=TOOLS[name]
    if kind=="module": return importlib.util.find_spec(target) is not None
    if kind=="command": return shutil.which(target) is not None
    if kind=="script": return Path(os.environ.get(target,"/nonexistent")).is_file()
    if kind=="browser":
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b=p.chromium.launch(headless=True); b.close()
        return True

class Missions:
    def __init__(self,path): self.memory=Memory(path)
    def run(self,mission,steps):
        for name,action in steps:
            key=json.dumps([mission,name])
            previous=self.memory.get(key)
            if previous and previous["status"]=="done": continue
            self.memory.put(key,{"status":"running"})
            try: result=action()
            except Exception as e:
                self.memory.put(key,{"status":"failed","error":str(e)})
                raise
            self.memory.put(key,{"status":"done","result":result})

def local_agent(model,prompt):
    model=Path(model).resolve()
    if not model.is_file(): raise FileNotFoundError(model)
    return execute(["llama-cli","-m",str(model),"-p",prompt,"-n","128","--no-display-prompt"],timeout=300)

def production(root,steps):
    root=Path(root);root.mkdir(parents=True,exist_ok=True)
    for action in steps: action()
    manifest=bridge(root)
    if not manifest: raise ValueError("No outputs")
    (root/"manifest.json").write_text(json.dumps(manifest,indent=2))
    qa(root,manifest)
    return manifest
