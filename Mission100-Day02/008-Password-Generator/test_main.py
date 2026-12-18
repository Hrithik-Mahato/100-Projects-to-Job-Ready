import unittest
from main import generate
class Tests(unittest.TestCase):
    def test_length(self): self.assertEqual(len(generate(20)),20)
    def test_groups(self):
        p=generate(16); self.assertTrue(any(c.islower() for c in p)); self.assertTrue(any(c.isupper() for c in p)); self.assertTrue(any(c.isdigit() for c in p)); self.assertTrue(any(c in '!@#$%' for c in p))
    def test_invalid(self):
        with self.assertRaises(ValueError): generate(3)
