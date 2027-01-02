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
            p.write_text('[{"id": "", "message": "x"}]')
            with self.assertRaises(ValueError):
                run(p, Path(d))
    def test_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            run(Path('sample.json'), p)
            self.assertEqual(run(Path('sample.json'), p), {'inserted': 0, 'total': 2})
