import unittest
from main import organize
from pathlib import Path
from tempfile import TemporaryDirectory
class Tests(unittest.TestCase):
    def test_copy(self):
        with TemporaryDirectory() as t:
            p=Path(t); s=p/'src'; s.mkdir(); (s/'a.TXT').write_text('hi'); d=p/'out'; self.assertEqual(organize(s,d),1); self.assertEqual((d/'txt'/'a.TXT').read_text(),'hi'); self.assertTrue((s/'a.TXT').exists()); self.assertEqual(organize(s,d),0)
    def test_no_extension(self):
        with TemporaryDirectory() as t:
            p=Path(t); s=p/'src'; s.mkdir(); (s/'note').touch(); self.assertEqual(organize(s,p/'out'),1); self.assertTrue((p/'out'/'other'/'note').exists())
