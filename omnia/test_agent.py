import unittest,tempfile
from pathlib import Path
from agent import Agent
from core import Memory

class AgentTests(unittest.TestCase):
    def test_execution(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"state.db"
            a=Agent(p,{"double":lambda value:value*2})
            mid,result=a.run("double 21",lambda g,t,h: {"done":True,"result":h[-1]["result"]} if h else {"tool":"double","args":{"value":21}})
            self.assertEqual(result,42)
            self.assertEqual(Memory(p).get(mid)["history"][0]["result"],42)
    def test_unknown(self):
        with tempfile.TemporaryDirectory() as d:
            a=Agent(Path(d)/"state.db",{})
            with self.assertRaises(ValueError): a.run("test",lambda *a:{"tool":"shell"})
    def test_budget(self):
        with tempfile.TemporaryDirectory() as d:
            a=Agent(Path(d)/"state.db",{"noop":lambda:0},max_steps=2)
            with self.assertRaises(RuntimeError): a.run("test",lambda *a:{"tool":"noop"})
