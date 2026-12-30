import unittest
from main import *

class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(solve(json.loads(Path("sample.json").read_text())), json.loads(Path("expected.json").read_text()))

    def test_edges(self):
        e=Editor(); e.undo(); self.assertEqual(e.text,'')
        e.write('a'); e.undo(); e.write('b'); e.redo(); self.assertEqual(e.text,'b')
        e.undo(); self.assertEqual(e.text,'')
        with self.assertRaises(ValueError): solve([{'op':'bad'}])

if __name__ == "__main__": unittest.main()
