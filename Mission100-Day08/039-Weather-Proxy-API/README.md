# 039-Weather-Proxy-API — Weather Proxy

AI-assisted learning example; student ne independently complete nahi kiya hai. Local demo, production app nahi.

## Problem aur analogy
Weather provider se data lekar simple JSON dena. Socho Receptionist jo doosre office se jawab lata hai.

## What, why, how
API ek darwaza hai jahan client request bhejta hai aur server JSON jawab deta hai. Is project mein HTTP client aur upstream errors seekhenge. FastAPI URL ko Python function se jodta hai.

## Prerequisites
Python 3.10+, functions, dictionaries, JSON aur Ubuntu terminal ki basic knowledge.

## File tree
```text
039-Weather-Proxy-API/
  app.py
  sample.json
  requirements.txt
  test_app.py
  README.md
  .gitignore
```

## Ubuntu setup
```bash
sudo apt install python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn app:app --reload
```
Browser mein http://127.0.0.1:8000/docs kholo. Ctrl+C se server band karo.

## Code step by step
1. Imports se framework aur tools milte hain. `app = FastAPI()` server application banata hai.
2. City ko lowercase banate hain. Provider default mein sample JSON padhta hai; LIVE_WEATHER=1 par HTTP request bhejta hai. Error aaye to 502 response milta hai.
3. Decorator HTTP method aur path ko function se jodta hai. Return value JSON ban jati hai. HTTPException error status bhejta hai.

## Sample input/output
Fresh app par doosre terminal mein:
```bash
curl 'http://127.0.0.1:8000/weather?city=chennai'
```
Expected JSON: `{"city": "chennai", "mode": "sample", "temperature_c": 30}`

## Common errors
- ModuleNotFoundError: venv activate karke requirements install karo.
- 422: input ka type ya required field check karo.
- Address already in use: pehle server band karo ya --port 8001 use karo.

## Tests
`python test_app.py` chalao. TestClient bina network server ke HTTP routes check karta hai. Expected: PASS. Test sample data use karta hai.

## Upgrades
Beginner: sample values badlo. Intermediate/advanced: Caching aur aur cities jodo. Live provider ko internet ke saath test karo.

## Interview questions
- GET aur POST mein farak? GET data padhta hai, POST naya action ya resource create kar sakta hai.
- 422 kyun? Request validation fail hui.
- Is project mein HTTP client aur upstream errors ka kya role hai? Upar code explanation se apne shabdon mein batao.

## Independent rebuild
Blank app.py banao. Pehle ek route likho, phir data model ya storage, phir error handling. Sample request chalao aur tests khud likho. Original code se compare karo.

Default data fictional hai, real weather nahi. Optional live mode: `LIVE_WEATHER=1 python -m uvicorn app:app`. Live network unverified.
