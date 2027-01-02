import unittest
import pandas as pd
from io import StringIO
from main import analyze

class Tests(unittest.TestCase):
    def test_sample(self):
        actual = analyze(pd.read_csv('sample.csv'))
        expected = pd.read_csv('expected.csv')
        pd.testing.assert_frame_equal(actual.reset_index(drop=True), expected)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            analyze(pd.read_csv(StringIO('category,quantity,price\nFood,-1,50\n')))
