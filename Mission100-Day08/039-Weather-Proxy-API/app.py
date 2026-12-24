from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import json
app = FastAPI()
import os
import httpx
from fastapi import Query
CITIES = {'chennai':(13.08,80.27),'delhi':(28.61,77.21)}
def provider(city):
    if os.getenv('LIVE_WEATHER') != '1':
        return json.loads(Path(__file__).with_name('sample.json').read_text())[city]
    lat, lon = CITIES[city]
    with httpx.Client(timeout=5) as client:
        r = client.get('https://api.open-meteo.com/v1/forecast', params={'latitude':lat,'longitude':lon,'current':'temperature_2m'})
        r.raise_for_status()
        return {'temperature_c':r.json()['current']['temperature_2m']}
@app.get('/weather')
def weather(city: str = Query(min_length=1)):
    city = city.strip().lower()
    if city not in CITIES: raise HTTPException(404,'Unsupported city')
    try: data = provider(city)
    except (httpx.HTTPError, ValueError, KeyError, TypeError):
        raise HTTPException(502,'Weather provider unavailable')
    return {'city':city,'mode':'live' if os.getenv('LIVE_WEATHER')=='1' else 'sample',**data}
