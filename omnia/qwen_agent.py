import json, subprocess, hashlib
from pathlib import Path
from tool_agent import ToolAgent

GRAMMAR = r'''
root ::= object
object ::= "{" ws string ws ":" ws value (ws "," ws string ws ":" ws value)* ws "}"
value ::= object | string | number | "true" | "false" | "null" | array
array ::= "[" ws (value (ws "," ws value)*)? ws "]"
string ::= "\"" ([^"\\\x00-\x1F] | "\\" ["\\/bfnrt])* "\""
number ::= "-"? [0-9]+ ("." [0-9]+)?
ws ::= [ \t\n\r]*
'''
class Qwen:
    def __init__(self,binary,model):
        self.binary=str(binary)
        self.model=str(model)
    def __call__(self,prompt):
        prompt="<|im_start|>system\nReturn only JSON. If history already contains the required tool result, return the final answer immediately; do not repeat the tool. Otherwise call the required tool. Use exactly {\"tool\":\"double\",\"args\":{\"value\":21}} format for tool calls, or {\"final\":\"answer\"} for completion. Available tools: double(value integer), write(name,text), read(name). Follow the goal and use actual history results.<|im_end|>\n<|im_start|>user\n"+prompt+"<|im_end|>\n<|im_start|>assistant\n"
        p=subprocess.run([self.binary,"-m",self.model,"-p",prompt,"--grammar",GRAMMAR,"--single-turn","--temp","0","-n","128","-c","2048","--no-display-prompt"],capture_output=True,text=True,timeout=180,check=True)
        raw=p.stdout.split('\n> EOF by user',1)[0].strip()
        obj,end=json.JSONDecoder().raw_decode(raw)
        if not isinstance(obj,dict): raise ValueError('Expected JSON object')
        return json.dumps(obj)
def workspace_tools(root):
    root=Path(root).resolve()
    root.mkdir(parents=True,exist_ok=True)
    def path(name):
        p=(root/name).resolve()
        if not p.is_relative_to(root) or p==root: raise ValueError("outside workspace")
        return p
    def write(name,text):
        p=path(name)
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(text,encoding="utf-8")
        return {"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
    def read(name):
        return path(name).read_text(encoding="utf-8")[:8192]
    return {"double":lambda value:value*2,"write":write,"read":read}
