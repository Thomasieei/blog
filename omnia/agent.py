import json, uuid
from core import Memory

class Agent:
    def __init__(self,path,tools,max_steps=8):
        self.memory=Memory(path)
        self.tools=dict(tools)
        self.max_steps=max_steps
    def run(self,goal,planner):
        mission=uuid.uuid4().hex
        history=[]
        self.memory.put(mission,{"goal":goal,"status":"running","history":history})
        try:
            for _ in range(self.max_steps):
                action=planner(goal,list(self.tools),json.loads(json.dumps(history)))
                if isinstance(action,str): action=json.loads(action)
                if action.get("done") is True:
                    self.memory.put(mission,{"goal":goal,"status":"done","history":history,"result":action.get("result")})
                    return mission,action.get("result")
                name=action["tool"]
                if name not in self.tools: raise ValueError("tool not allowed")
                args=action.get("args",{})
                if not isinstance(args,dict): raise ValueError("invalid arguments")
                result=self.tools[name](**args)
                history.append({"tool":name,"args":args,"result":result})
                self.memory.put(mission,{"goal":goal,"status":"running","history":history})
            raise RuntimeError("step budget exhausted")
        except Exception as e:
            self.memory.put(mission,{"goal":goal,"status":"failed","history":history,"error":str(e)})
            raise
