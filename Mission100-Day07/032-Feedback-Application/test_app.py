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
        self.assertEqual(self.client.post('/', data={'message':'Good'}).status_code,302)
        self.assertIn(b'Good', self.client.get('/').data)
        self.assertEqual(self.client.post('/', data={'message':''}).status_code,400)
