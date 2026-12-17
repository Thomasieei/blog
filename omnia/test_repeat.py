import unittest,tempfile,json
from pathlib import Path
from tool_agent import ToolAgent
class RepeatTest(unittest.TestCase):
    def test_repeat(self):
        calls=[]
        replies=iter([{"tool":"double","args":{"value":21}},{"tool":"double","args":{"value":21}},{"final":"42"}])
        with tempfile.TemporaryDirectory() as d:
            a=ToolAgent(lambda p:json.dumps(next(replies)),{"double":lambda value:calls.append(value) or value*2},str(Path(d)/"db"))
            self.assertEqual(a.run("test","double once"),"42")
            self.assertEqual(calls,[21])
            self.assertEqual(a.memory.get("test")[1]["kind"],"error")
