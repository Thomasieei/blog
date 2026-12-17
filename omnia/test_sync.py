import unittest,tempfile
from pathlib import Path
from sync import Sync,Conflict
class Remote:
    def __init__(self): self.rows={}
    def get(self,k): return self.rows.get(k)
    def cas(self,k,v,r):
        if self.rows.get(k,(None,0))[1]!=r:return None
        self.rows[k]=(v,r+1);return r+1
class Tests(unittest.TestCase):
    def test_roundtrip_conflict(self):
        with tempfile.TemporaryDirectory() as d:
            r=Remote(); a=Sync(Path(d)/'a',r);b=Sync(Path(d)/'b',r)
            a.put('k',42);self.assertEqual(a.sync('k'),1)
            b.sync('k');self.assertEqual(b.get('k'),42)
            a.put('k',43);a.sync('k');b.put('k',44)
            with self.assertRaises(Conflict):b.sync('k')
            self.assertEqual(b.get('k'),44);self.assertEqual(r.get('k'),(43,2))
            a.db.close();b.db.close()
if __name__=='__main__':unittest.main()
