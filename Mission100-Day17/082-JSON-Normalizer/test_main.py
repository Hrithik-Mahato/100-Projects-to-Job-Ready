import unittest, tempfile, json
from pathlib import Path
from main import run

class PipelineTests(unittest.TestCase):
    def test_sample(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(run(Path('sample.json'), Path(d)), json.loads(Path('expected.json').read_text()))
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'bad.txt'
            p.write_text('[{"id": 1, "items": [{"product": "Pen", "quantity": 0}]}]')
            with self.assertRaises(ValueError):
                run(p, Path(d))
    def test_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            run(Path('sample.json'), p)
            self.assertEqual(run(Path('sample.json'), p), [{'order_id': 1, 'product': 'Pen', 'quantity': 2}, {'order_id': 1, 'product': 'Book', 'quantity': 1}])
