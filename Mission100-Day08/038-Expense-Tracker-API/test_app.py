import os, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['EXPENSE_DB']=str(Path(tmp)/'test.db')
    os.environ['LIVE_WEATHER']='0'
    from app import app
    from fastapi.testclient import TestClient
    c=TestClient(app)
    sample=json.loads(Path(__file__).with_name('sample.json').read_text())
    assert c.get('/summary').json()=={'total_paise':0}; assert c.post('/expenses',json=sample).status_code==201; assert c.get('/summary').json()=={'total_paise':5000}; assert c.get('/expenses').json()[0]['category']=='Food'; assert c.post('/expenses',json={'category':'Food','paise':0}).status_code==422
    print("PASS")
