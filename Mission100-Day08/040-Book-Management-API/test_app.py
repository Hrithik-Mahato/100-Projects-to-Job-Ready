import os, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['EXPENSE_DB']=str(Path(tmp)/'test.db')
    os.environ['LIVE_WEATHER']='0'
    from app import app
    from fastapi.testclient import TestClient
    c=TestClient(app)
    sample=json.loads(Path(__file__).with_name('sample.json').read_text())
    assert len(c.get('/books?q=python').json())==1; assert c.get('/books?offset=1&limit=1').json()[0]['id']==2; assert c.get('/books/99').status_code==404; assert c.get('/books?limit=0').status_code==422; assert '/books' in c.get('/openapi.json').json()['paths']
    print("PASS")
