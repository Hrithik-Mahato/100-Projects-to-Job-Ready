import unittest
from main import *

class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(solve(json.loads(Path("sample.json").read_text())), json.loads(Path("expected.json").read_text()))

    def test_edges(self):
        self.assertEqual(binary([], 2), -1)
        self.assertEqual(linear([3, 5], 8), -1)
        self.assertEqual(binary([1, 2, 3], 1), 0)
        with self.assertRaises(ValueError): solve({'values':[2,1], 'target':1})

if __name__ == "__main__": unittest.main()
