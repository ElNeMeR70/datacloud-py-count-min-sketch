import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        cm = core.CountMin(); cm.add('ip1', 5); self.assertGreaterEqual(cm.query('ip1'), 5)
if __name__=='__main__': unittest.main()
