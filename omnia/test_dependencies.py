import unittest
from dependencies import order
class DependenciesTest(unittest.TestCase):
    def test_order(self):
        self.assertEqual(order({"qa":["android","render"],"render":[],"android":[]}),["android","render","qa"])
    def test_cycle(self):
        with self.assertRaises(ValueError): order({"a":["b"],"b":["a"]})
    def test_unknown(self):
        with self.assertRaises(ValueError): order({"a":["missing"]})
