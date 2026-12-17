import tempfile, unittest
from pathlib import Path
from tool_agent import ToolAgent
class AgentTests(unittest.TestCase):
    def test_execution_resume(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"state.db"
            replies=iter(['{"tool":"double","args":{"value":21}}','{"final":"42"}'])
            a=ToolAgent(lambda _:next(replies),{"double":lambda value:value*2},p)
            self.assertEqual(a.run("m","double 21"),"42")
            self.assertEqual(a.memory.get("m")[0]["result"],42)
            b=ToolAgent(lambda _:self.fail("reexecuted"),{},p)
            self.assertEqual(b.run("m","double 21"),"42")
    def test_denial(self):
        with tempfile.TemporaryDirectory() as d:
            a=ToolAgent(lambda _:'{"tool":"shell","args":{}}',{},Path(d)/"s.db",2)
            with self.assertRaises(RuntimeError):a.run("m","test")
            self.assertEqual(len(a.memory.get("m")),2)
            self.assertTrue(all(x["kind"]=="error" for x in a.memory.get("m")))
