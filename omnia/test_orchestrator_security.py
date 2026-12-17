import unittest,tempfile
from pathlib import Path
from orchestrator import Orchestrator
class SecurityTest(unittest.TestCase):
    def test_outside_and_symlink(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d); root=p/"work"; o=Orchestrator(root)
            (p/"outside").write_text("private")
            (root/"link").symlink_to(p/"outside")
            for name in ("../outside","link",str(p/"outside")):
                with self.assertRaises(ValueError): o.digest([name])
    def test_missing_output(self):
        with tempfile.TemporaryDirectory() as d:
            o=Orchestrator(d)
            with self.assertRaises(ValueError): o.run("m",[("bad",lambda:None,["missing"])])
