import unittest
from main import score
class Tests(unittest.TestCase):
    def test_correct(self): self.assertEqual(score([{'answer':'Python'}],[' python ']),1)
    def test_wrong(self): self.assertEqual(score([{'answer':'4'}],['5']),0)
    def test_mismatch(self):
        with self.assertRaises(ValueError): score([],['x'])
