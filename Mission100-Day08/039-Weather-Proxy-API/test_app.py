import os, tempfile, json
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ['EXPENSE_DB']=str(Path(tmp)/'test.db')
    os.environ['LIVE_WEATHER']='0'
    from app import app
    from fastapi.testclient import TestClient
    c=TestClient(app)
    sample=json.loads(Path(__file__).with_name('sample.json').read_text())
    assert c.get('/weather?city=Chennai').json()['temperature_c']==30; assert c.get('/weather?city=unknown').status_code==404; assert c.get('/weather').status_code==422; import httpx; from unittest.mock import patch; 
    with patch('app.provider',side_effect=httpx.ConnectError('offline')): assert c.get('/weather?city=chennai').status_code==502
    print("PASS")
