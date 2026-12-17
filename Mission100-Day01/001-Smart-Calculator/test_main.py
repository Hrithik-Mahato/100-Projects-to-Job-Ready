import unittest
from main import *

class ProjectTests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(calculate(20,"+",30), 50)
    def test_valid_1(self):
        self.assertEqual(calculate(8,"/",2), 4)
    def test_valid_2(self):
        self.assertEqual(calculate(4,"*",3), 12)
    def test_invalid_0(self):
        with self.assertRaises(ValueError):
            calculate(1,"/",0)
    def test_invalid_1(self):
        with self.assertRaises(ValueError):
            calculate(1,"?",2)
