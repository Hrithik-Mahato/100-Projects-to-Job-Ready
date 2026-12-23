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
        self.client.post('/',data={'text':'First post'})
        self.assertIn(b'First post',self.client.get('/').data)
        self.client.post('/edit/1',data={'text':'Changed'})
        self.assertIn(b'Changed',self.client.get('/').data)
        self.client.post('/delete/1')
        self.assertNotIn(b'Changed',self.client.get('/').data)
