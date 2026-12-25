import unittest
from main import *

class Tests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(demo(), True)
    def test_case_1(self):
        self.assertFalse(verify("wrong",hash_password("right")))
    def test_case_2(self):
        self.assertNotEqual(hash_password("same"),hash_password("same"))
