import os, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['EXPENSE_DB']=str(Path(tmp)/'test.db')
    os.environ['LIVE_WEATHER']='0'
    from app import app
    from fastapi.testclient import TestClient
    c=TestClient(app)
    sample=json.loads(Path(__file__).with_name('sample.json').read_text())
    assert c.post('/products',json=sample).status_code==201; assert c.post('/products/Pen/sell',json={'quantity':3}).json()=={'stock':7}; assert c.post('/products/Pen/sell',json={'quantity':8}).status_code==409; assert c.post('/products',json={'name':'Bad','stock':-1}).status_code==422
    print("PASS")
