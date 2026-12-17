import unittest,tempfile,subprocess,sys
from pathlib import Path
from orchestrator import Orchestrator
class RepeatedCrash(unittest.TestCase):
    def test_ten_interruptions(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            script="""import os,sys
from pathlib import Path
from orchestrator import Orchestrator
p=Path(sys.argv[1])
def first():
    with (p/'a').open('a') as f: f.write('A')
def crash(): os._exit(73)
Orchestrator(p).run('m',[('a',first,['a']),('b',crash,['b'])])
"""
            for _ in range(10):
                self.assertEqual(subprocess.run([sys.executable,'-c',script,d],cwd=Path(__file__).parent).returncode,73)
            self.assertEqual((root/'a').read_text(),'A')
            calls=[]
            def first(): calls.append('a'); (root/'a').write_text('A')
            def second(): calls.append('b'); (root/'b').write_text('B')
            steps=[('a',first,['a']),('b',second,['b'])]
            Orchestrator(root).run('m',steps)
            self.assertEqual(calls,['b'])
            (root/'b').unlink()
            Orchestrator(root).run('m',steps)
            self.assertEqual(calls,['b','b'])
