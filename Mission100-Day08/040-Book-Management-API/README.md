# 040-Book-Management-API — Book Management

AI-assisted learning example; student ne independently complete nahi kiya hai. Local demo, production app nahi.

## Problem aur analogy
Books search aur pagination ke saath dikhana. Socho Library ka searchable catalogue.

## What, why, how
API ek darwaza hai jahan client request bhejta hai aur server JSON jawab deta hai. Is project mein Response models, query parameters aur OpenAPI seekhenge. FastAPI URL ko Python function se jodta hai.

## Prerequisites
Python 3.10+, functions, dictionaries, JSON aur Ubuntu terminal ki basic knowledge.

## File tree
```text
040-Book-Management-API/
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
2. Book model response ka shape batata hai. List comprehension matching books chunti hai. Slice offset aur limit se page banata hai. FastAPI OpenAPI docs banata hai.
3. Decorator HTTP method aur path ko function se jodta hai. Return value JSON ban jati hai. HTTPException error status bhejta hai.

## Sample input/output
Fresh app par doosre terminal mein:
```bash
curl 'http://127.0.0.1:8000/books?q=python'
```
Expected JSON: `[{"id": 1, "title": "Python Basics", "author": "Asha"}]`

## Common errors
- ModuleNotFoundError: venv activate karke requirements install karo.
- 422: input ka type ya required field check karo.
- Address already in use: pehle server band karo ya --port 8001 use karo.

## Tests
`python test_app.py` chalao. TestClient bina network server ke HTTP routes check karta hai. Expected: PASS. Test sample data use karta hai.

## Upgrades
Beginner: sample values badlo. Intermediate/advanced: Book creation, database aur cursor pagination jodo.

## Interview questions
- GET aur POST mein farak? GET data padhta hai, POST naya action ya resource create kar sakta hai.
- 422 kyun? Request validation fail hui.
- Is project mein Response models, query parameters aur OpenAPI ka kya role hai? Upar code explanation se apne shabdon mein batao.

## Independent rebuild
Blank app.py banao. Pehle ek route likho, phir data model ya storage, phir error handling. Sample request chalao aur tests khud likho. Original code se compare karo.
