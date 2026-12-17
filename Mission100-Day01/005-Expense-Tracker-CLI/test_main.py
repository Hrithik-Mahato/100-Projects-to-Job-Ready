import unittest
from main import *

class ProjectTests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(total([]), 0)
    def test_valid_1(self):
        self.assertEqual(total([("tea",10),("rice",40)]), 50)
    def test_invalid_0(self):
        with self.assertRaises(ValueError):
            add_expense([],"",10)
    def test_invalid_1(self):
        with self.assertRaises(ValueError):
            add_expense([],"tea",0)
    def test_add(self):
        items = []
        add_expense(items, " tea ", 10)
        self.assertEqual(items, [("tea", 10)])
