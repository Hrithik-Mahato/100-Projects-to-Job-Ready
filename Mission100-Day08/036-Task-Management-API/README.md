# 036-Task-Management-API — Task Management

AI-assisted learning example; student ne independently complete nahi kiya hai. Local demo, production app nahi.

## Problem aur analogy
Task create, read, update aur delete karna. Socho School ki homework diary.

## What, why, how
API ek darwaza hai jahan client request bhejta hai aur server JSON jawab deta hai. Is project mein CRUD aur HTTP methods seekhenge. FastAPI URL ko Python function se jodta hai.

## Prerequisites
Python 3.10+, functions, dictionaries, JSON aur Ubuntu terminal ki basic knowledge.

## File tree
```text
036-Task-Management-API/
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
2. Task model title aur done check karta hai. Dictionary ID se task rakhti hai. POST naya ID banata hai; GET padhta hai; PUT replace karta hai; DELETE hatata hai.
3. Decorator HTTP method aur path ko function se jodta hai. Return value JSON ban jati hai. HTTPException error status bhejta hai.

## Sample input/output
Fresh app par doosre terminal mein:
```bash
curl -X POST http://127.0.0.1:8000/tasks -H 'Content-Type: application/json' -d '{"title": "Revise Linux"}'
```
Expected JSON: `{"id": 1, "title": "Revise Linux", "done": false}`

## Common errors
- ModuleNotFoundError: venv activate karke requirements install karo.
- 422: input ka type ya required field check karo.
- Address already in use: pehle server band karo ya --port 8001 use karo.

## Tests
`python test_app.py` chalao. TestClient bina network server ke HTTP routes check karta hai. Expected: PASS. Test sample data use karta hai.

## Upgrades
Beginner: sample values badlo. Intermediate/advanced: SQLite mein tasks save karo; phir pagination jodo.

## Interview questions
- GET aur POST mein farak? GET data padhta hai, POST naya action ya resource create kar sakta hai.
- 422 kyun? Request validation fail hui.
- Is project mein CRUD aur HTTP methods ka kya role hai? Upar code explanation se apne shabdon mein batao.

## Independent rebuild
Blank app.py banao. Pehle ek route likho, phir data model ya storage, phir error handling. Sample request chalao aur tests khud likho. Original code se compare karo.

Data memory mein hai; restart par reset hoga. Single-process demo hai.
