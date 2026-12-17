import tempfile, unittest, sys
from pathlib import Path
from core import Memory, bridge, qa, agents, execute
class Tests(unittest.TestCase):
    def test_memory(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"memory.db"
            Memory(p).put("project",{"version":6})
            self.assertEqual(Memory(p).get("project"),{"version":6})
    def test_bridge_and_qa(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"asset";p.write_text("original")
            m=bridge(d);qa(d,m)
            p.write_text("changed")
            with self.assertRaises(ValueError):qa(d,m)
    def test_agents(self):
        self.assertEqual(agents([lambda:2+2,lambda:3*3]),[4,9])
    def test_execution(self):
        self.assertEqual(execute([sys.executable,"-c","print(42)"]).strip(),"42")
    def test_failure(self):
        import subprocess
        with self.assertRaises(subprocess.CalledProcessError):
            execute([sys.executable,"-c","raise SystemExit(2)"])
if __name__=="__main__":unittest.main()
