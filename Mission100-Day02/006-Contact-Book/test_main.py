import unittest
from main import add, load, save
from pathlib import Path
from tempfile import TemporaryDirectory
class Tests(unittest.TestCase):
    def test_add(self):
        d = {}; add(d, 'Asha', '123'); self.assertEqual(d['Asha'], '123')
    def test_invalid(self):
        with self.assertRaises(ValueError): add({}, '', 'abc')
    def test_roundtrip(self):
        with TemporaryDirectory() as t:
            p = Path(t)/'data.json'; self.assertEqual(load(p), {}); save(p, {'A':'1'}); self.assertEqual(load(p), {'A':'1'})
