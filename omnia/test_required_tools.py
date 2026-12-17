import unittest,tempfile
from pathlib import Path
from tool_agent import ToolAgent
class RequiredTest(unittest.TestCase):
    def test_premature_final(self):
        with tempfile.TemporaryDirectory() as d:
            replies=iter(['{"final":"early"}','{"tool":"write","args":{}}','{"final":"done"}'])
            a=ToolAgent(lambda _:next(replies),{"write":lambda:42},str(Path(d)/"m.db"))
            self.assertEqual(a.run("m","test",required_tools=["write"]),"done")
            self.assertEqual(a.memory.get("m")[0]["kind"],"error")
