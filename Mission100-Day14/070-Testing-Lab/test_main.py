import unittest
from main import *

class Tests(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(solve(json.loads(Path("sample.json").read_text())), json.loads(Path("expected.json").read_text()))

    def test_edges(self):
        from unittest.mock import Mock
        self.assertEqual(delivery_fee(499),40); self.assertEqual(delivery_fee(500),0)
        pay=Mock(return_value=False); self.assertEqual(checkout(500,pay),{'status':'declined','amount':500}); pay.assert_called_once_with(500)
        pay=Mock(); self.assertRaises(ValueError,checkout,-1,pay); pay.assert_not_called()
        with self.assertRaises(ValueError): delivery_fee(True)

if __name__ == "__main__": unittest.main()
