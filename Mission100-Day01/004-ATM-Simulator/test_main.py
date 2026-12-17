import unittest
from main import *

class ProjectTests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(transact(1000,"deposit",200), 1200)
    def test_valid_1(self):
        self.assertEqual(transact(1000,"withdraw",200), 800)
    def test_valid_2(self):
        self.assertEqual(transact(1000,"withdraw",1000), 0)
    def test_invalid_0(self):
        with self.assertRaises(ValueError):
            transact(1000,"withdraw",1001)
    def test_invalid_1(self):
        with self.assertRaises(ValueError):
            transact(1000,"deposit",0)
    def test_invalid_2(self):
        with self.assertRaises(ValueError):
            transact(1000,"other",1)
