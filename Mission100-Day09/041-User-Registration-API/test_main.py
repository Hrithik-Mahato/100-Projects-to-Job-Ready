import unittest
from main import *

class Tests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(demo(), 201)
    def test_case_1(self):
        r=Registry(); self.assertEqual(r.register("bad"),400)
    def test_case_2(self):
        r=Registry(); r.register("a@example.org"); self.assertEqual(r.register("A@example.org"),409)
