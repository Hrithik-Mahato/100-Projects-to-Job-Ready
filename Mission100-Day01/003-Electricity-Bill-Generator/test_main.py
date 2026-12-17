import unittest
from main import *

class ProjectTests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(bill(0), 0)
    def test_valid_1(self):
        self.assertEqual(bill(100), 500)
    def test_valid_2(self):
        self.assertEqual(bill(150), 850)
    def test_valid_3(self):
        self.assertEqual(bill(200), 1200)
    def test_valid_4(self):
        self.assertEqual(bill(201), 1210)
    def test_invalid_0(self):
        with self.assertRaises(ValueError):
            bill(-1)
