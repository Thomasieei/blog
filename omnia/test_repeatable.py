import unittest,tempfile,json
from pathlib import Path
from tool_agent import ToolAgent
class RepeatableTest(unittest.TestCase):
    def test_observation(self):
        calls=[]
        replies=iter([{"tool":"observe","args":{}},{"tool":"observe","args":{}},{"final":"done"}])
        with tempfile.TemporaryDirectory() as d:
            a=ToolAgent(lambda p:json.dumps(next(replies)),{"observe":lambda:calls.append(1) or len(calls)},str(Path(d)/"db"),repeatable_tools={"observe"})
            self.assertEqual(a.run("test","observe twice"),"done")
            self.assertEqual(len(calls),2)
            self.assertEqual(a.memory.get("test")[1]["result"],2)
