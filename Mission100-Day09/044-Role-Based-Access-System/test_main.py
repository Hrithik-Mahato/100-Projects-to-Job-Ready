import unittest
from main import *

class Tests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(demo(), 403)
    def test_case_1(self):
        self.assertEqual(authorize(None,"read"),401)
    def test_case_2(self):
        self.assertEqual(authorize("admin","delete"),200)
