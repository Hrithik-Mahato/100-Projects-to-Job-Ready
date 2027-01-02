import unittest
import pandas as pd
from io import StringIO
from main import analyze

class Tests(unittest.TestCase):
    def test_sample(self):
        actual = analyze(pd.read_csv('sample.csv'))
        expected = pd.read_csv('expected.csv')
        pd.testing.assert_frame_equal(actual.reset_index(drop=True), expected)
    def test_empty(self):
        self.assertEqual(analyze(pd.DataFrame(columns=['name','city']))['count'].tolist(), [0,0,0])
