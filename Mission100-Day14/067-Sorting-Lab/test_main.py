import unittest
from main import *

class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(solve(json.loads(Path("sample.json").read_text())), json.loads(Path("expected.json").read_text()))

    def test_edges(self):
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(insertion([3,3]), [3,3])
        a = [3,1]; insertion(a); self.assertEqual(a,[3,1])
        for a in ([9,8,7], [1,2,3], [0,-2,0]):
            self.assertEqual(merge_sort(a), sorted(a)); self.assertEqual(insertion(a), sorted(a))

if __name__ == "__main__": unittest.main()
