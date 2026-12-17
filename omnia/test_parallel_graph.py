import unittest,tempfile,threading,time
from pathlib import Path
from parallel_graph import run
class ParallelTest(unittest.TestCase):
    def test_parallel_repair(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); barrier=threading.Barrier(2); calls=[]
            def action(n,wait=False):
                def f():
                    if wait: barrier.wait(timeout=3)
                    calls.append(n); (root/n).write_text(n)
                return f
            tasks={"a":([],action("a",True),["a"]),"b":([],action("b",True),["b"]),"qa":(["a","b"],action("qa"),["qa"])}
            self.assertEqual(run(root,"m",tasks),{"a","b","qa"})
            self.assertEqual(run(root,"m",tasks),set())
            (root/"a").write_text("bad")
            tasks["a"]=([],action("a"),["a"])
            self.assertEqual(run(root,"m",tasks),{"a","qa"})
            self.assertEqual(calls.count("b"),1)
    def test_overlap(self):
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                run(d,"m",{"a":([],lambda:None,["x"]),"b":([],lambda:None,["x"])})
    def test_benchmark(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def task(n):
                def f(): time.sleep(.2); (root/n).write_text(n)
                return f
            tasks={n:([],task(n),[n]) for n in ("a","b")}
            start=time.perf_counter(); run(root,"serial",tasks,1); serial=time.perf_counter()-start
            start=time.perf_counter(); run(root,"parallel",tasks,2); parallel=time.perf_counter()-start
            print("PARALLEL_METRICS",serial,parallel,serial/parallel)
