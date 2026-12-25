import unittest
from main import *

class Tests(unittest.TestCase):
    def test_demo(self):
        self.assertEqual(demo(), 'learner')
    def test_case_1(self):
        t=Tokens(); k=t.issue("a"); t.revoke(k); self.assertIsNone(t.authenticate(k))
    def test_case_2(self):
        now=[0]; t=Tokens(lambda:now[0]); k=t.issue("a",1); now[0]=1; self.assertIsNone(t.authenticate(k))
