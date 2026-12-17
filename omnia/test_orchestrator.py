import unittest,tempfile,subprocess,sys
from pathlib import Path
from orchestrator import Orchestrator
class OrchestratorTest(unittest.TestCase):
    def test_restart(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            script="""import os,sys
from pathlib import Path
from orchestrator import Orchestrator
p=Path(sys.argv[1])
def first(): (p/'a').write_text('first')
def crash(): os._exit(73)
Orchestrator(p).run('m',[('a',first,['a']),('b',crash,['b'])])
"""
            p=subprocess.run([sys.executable,'-c',script,d],cwd=Path(__file__).parent)
            self.assertEqual(p.returncode,73)
            calls=[]
            def first(): calls.append('a'); (root/'a').write_text('first')
            def second(): calls.append('b'); (root/'b').write_text('second')
            steps=[('a',first,['a']),('b',second,['b'])]
            Orchestrator(root).run('m',steps)
            self.assertEqual(calls,['b'])
            (root/'a').write_text('corrupt')
            Orchestrator(root).run('m',steps)
            self.assertEqual(calls,['b','a','b'])
