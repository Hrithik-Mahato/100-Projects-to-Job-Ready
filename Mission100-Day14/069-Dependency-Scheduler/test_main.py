import unittest
from main import *

class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(solve(json.loads(Path("sample.json").read_text())), json.loads(Path("expected.json").read_text()))

    def test_edges(self):
        self.assertEqual(solve({}), [])
        self.assertEqual(solve({'a':[], 'b':['a','a']}), ['a','b'])
        with self.assertRaises(ValueError): solve({'a':['b'],'b':['a']})
        with self.assertRaises(ValueError): solve({'a':['missing']})

if __name__ == "__main__": unittest.main()
