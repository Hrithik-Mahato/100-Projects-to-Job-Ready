import unittest
from main import *

class ProjectTests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(grade(90), 'A')
    def test_valid_1(self):
        self.assertEqual(grade(75), 'B')
    def test_valid_2(self):
        self.assertEqual(grade(60), 'C')
    def test_valid_3(self):
        self.assertEqual(grade(40), 'D')
    def test_valid_4(self):
        self.assertEqual(grade(39), 'F')
    def test_invalid_0(self):
        with self.assertRaises(ValueError):
            grade(-1)
    def test_invalid_1(self):
        with self.assertRaises(ValueError):
            grade(101)
