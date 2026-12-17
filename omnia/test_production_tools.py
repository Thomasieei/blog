import unittest,tempfile
from pathlib import Path
from production_tools import production_tools
class ProductionTest(unittest.TestCase):
    def test_syntax(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"sample.py"
            p.write_text("x=42")
            t=production_tools(d)
            self.assertEqual(t["python_syntax"]("sample.py"),{"valid":True})
            p.write_text("x=")
            with self.assertRaises(SyntaxError):t["python_syntax"]("sample.py")
            with self.assertRaises(ValueError):t["python_syntax"]("../outside.py")
