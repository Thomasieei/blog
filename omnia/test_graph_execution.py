import unittest,tempfile
from pathlib import Path
from dependencies import run_graph
from orchestrator import Orchestrator
class GraphExecution(unittest.TestCase):
    def test_graph_resume(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); calls=[]
            def task(n):
                def action():
                    calls.append(n)
                    (root/n).write_text(n)
                return action
            tasks={"qa":(["render","apk"],task("qa"),["qa"]),"render":([],task("render"),["render"]),"apk":([],task("apk"),["apk"])}
            run_graph(Orchestrator(root),"m",tasks)
            run_graph(Orchestrator(root),"m",tasks)
            self.assertEqual(calls,["render","apk","qa"])
    def test_cycle_no_side_effect(self):
        with tempfile.TemporaryDirectory() as d:
            calls=[]
            with self.assertRaises(ValueError):
                run_graph(Orchestrator(d),"m",{"a":(["a"],lambda:calls.append(1),[])})
            self.assertEqual(calls,[])
