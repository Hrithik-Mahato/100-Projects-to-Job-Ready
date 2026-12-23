import unittest, tempfile
from pathlib import Path
from app import app
class AppTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        app.config.update(TESTING=True,DATABASE=str(Path(self.tmp.name)/'test.db'))
        self.client=app.test_client()
    def test_flow(self):
        self.client.post('/',data={'name':'Asha','marks':'80'})
        self.assertIn(b'Asha',self.client.get('/').data)
        self.assertIn(b'80.0',self.client.get('/').data)
        self.assertEqual(self.client.post('/',data={'name':'Ravi','marks':'101'}).status_code,400)
