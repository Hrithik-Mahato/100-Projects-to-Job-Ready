import os, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['EXPENSE_DB']=str(Path(tmp)/'test.db')
    os.environ['LIVE_WEATHER']='0'
    from app import app
    from fastapi.testclient import TestClient
    c=TestClient(app)
    sample=json.loads(Path(__file__).with_name('sample.json').read_text())
    r=c.post('/tasks',json=sample); assert r.status_code==201; k=r.json()['id']; assert c.get(f'/tasks/{k}').json()['title']=='Revise Linux'; assert c.put(f'/tasks/{k}',json={'title':'Done','done':True}).json()['done']; assert c.delete(f'/tasks/{k}').status_code==204; assert c.get(f'/tasks/{k}').status_code==404
    print("PASS")
