import json
from core import Memory

class ToolAgent:
    def __init__(self,model,tools,path,max_steps=8,repeatable_tools=()):
        self.model=model
        self.tools=dict(tools)
        self.memory=Memory(path)
        self.max_steps=max_steps
        self.repeatable_tools=frozenset(repeatable_tools)
        if not self.repeatable_tools <= self.tools.keys(): raise ValueError('unknown repeatable tool')
    def run(self,mission,goal,required_tools=()):
        required=set(required_tools)
        if not required <= self.tools.keys(): raise ValueError('unknown required tool')
        history=self.memory.get(mission) or []
        if history and history[-1].get("kind")=="final" and required <= {x.get("name") for x in history if x.get("kind")=="tool"}:
            return history[-1]["answer"]
        for _ in range(self.max_steps):
            raw=self.model(json.dumps({"goal":goal,"tools":list(self.tools),"history":history,"remaining_tools":sorted(required-{x.get("name") for x in history if x.get("kind")=="tool"}),"instruction":"Return JSON with tool and args, or final."},ensure_ascii=False))
            try:
                action=json.loads(raw)
                if not isinstance(action,dict): raise ValueError("object required")
                if "final" in action:
                    missing=required-{x.get("name") for x in history if x.get("kind")=="tool"}
                    if missing: raise ValueError("Mission incomplete; remaining tools: "+", ".join(sorted(missing)))
                    answer=str(action["final"])
                    history.append({"kind":"final","answer":answer})
                    self.memory.put(mission,history)
                    return answer
                name=action["tool"]
                args=action.get("args",{})
                if name not in self.tools or not isinstance(args,dict): raise ValueError("tool not allowed or invalid arguments")
                previous=next((x for x in reversed(history) if x.get("kind")=="tool" and x.get("name")==name and x.get("args")==args),None)
                if previous is not None and name not in self.repeatable_tools:
                    raise ValueError("Repeated identical tool call; use the existing result or finish")
                result=self.tools[name](**args)
                json.dumps(result)
                event={"kind":"tool","name":name,"args":args,"result":result}
            except Exception as e:
                event={"kind":"error","error":str(e)}
            history.append(event)
            self.memory.put(mission,history)
        raise RuntimeError("step budget exhausted")
