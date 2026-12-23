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
        self.assertEqual(self.client.get('/private').status_code,401)
        self.assertEqual(self.client.post('/',data={'username':'learner','password':'wrong'}).status_code,401)
        self.client.post('/',data={'username':'learner','password':'demo-pass-123'})
        self.assertIn(b'Private area',self.client.get('/private').data)
        self.client.post('/logout')
        self.assertEqual(self.client.get('/private').status_code,401)
