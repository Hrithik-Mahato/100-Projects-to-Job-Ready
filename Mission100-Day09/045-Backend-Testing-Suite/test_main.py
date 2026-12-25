import unittest
from main import *

class Tests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(demo(), 201)
    def test_case_1(self):
        b=Booking(2); self.assertEqual(b.reserve(3),409); self.assertEqual(b.seats,2)
    def test_case_2(self):
        b=Booking(2); self.assertEqual(b.reserve(0),400); self.assertEqual(b.reserve(2),201); self.assertEqual(b.seats,0)
