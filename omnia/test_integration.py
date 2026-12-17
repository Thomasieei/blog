import tempfile, unittest
from pathlib import Path
from integration import Missions, production, TOOLS, local_agent
class Integration(unittest.TestCase):
    def test_probe_fresh_process(self):
        import subprocess, sys
        subprocess.run([sys.executable,"-S","-c","from integration import probe; assert probe('LangGraph') is False"],cwd=str(Path(__file__).parent),check=True)
    def test_registry(self): self.assertEqual(len(TOOLS),17)
    def test_resume(self):
        with tempfile.TemporaryDirectory() as d:
            db=Path(d)/"state.db"; calls=[]
            def fail(): raise RuntimeError("interrupted")
            with self.assertRaises(RuntimeError):
                Missions(db).run("job",[("first",lambda:calls.append(1)),("second",fail)])
            Missions(db).run("job",[("first",lambda:calls.append(1)),("second",lambda:calls.append(2))])
            self.assertEqual(calls,[1,2])
    def test_production(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"result.txt"
            self.assertIn("result.txt",production(d,[lambda:p.write_text("output")]))
    def test_missing_model(self):
        with self.assertRaises(FileNotFoundError):local_agent("/nonexistent/model.gguf","test")
