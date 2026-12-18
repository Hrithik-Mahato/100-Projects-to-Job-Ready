import unittest
from main import set_stock, sell, delete, load, save
from tempfile import TemporaryDirectory
from pathlib import Path
class Tests(unittest.TestCase):
    def test_sale(self):
        d={}; set_stock(d,'Pen',10); sell(d,'Pen',3); self.assertEqual(d['Pen'],7); delete(d,'Pen'); self.assertEqual(d,{})
    def test_invalid(self):
        with self.assertRaises(ValueError): set_stock({},'Pen',-1)
        with self.assertRaises(ValueError): sell({'Pen':2},'Pen',3)
    def test_persistence(self):
        with TemporaryDirectory() as t:
            p=Path(t)/'stock.json'; self.assertEqual(load(p),{}); save(p,{'Pen':7}); self.assertEqual(load(p),{'Pen':7})
