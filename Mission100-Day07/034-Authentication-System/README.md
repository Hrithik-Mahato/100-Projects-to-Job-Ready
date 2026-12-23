# 034-Authentication-System — Login
AI-assisted learning example; user-completed work nahi hai.

## Problem, what aur why
School ID card se entry jaisi login. Hum password hashing aur session seekhne ke liye ek chhota web app banate hain. Browser request bhejta hai, Flask function chalata hai aur HTML response deta hai.

## Files
```
app.py
requirements.txt
templates/index.html
test_app.py
sample.txt
.gitignore
```
## Setup (Python 3.9+; supported newer Python recommended)
Windows PowerShell, project folder mein:
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```
Ubuntu WSL:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```
Agar venv missing ho to Ubuntu mein `sudo apt install python3-venv`.
Browser mein http://127.0.0.1:5000 kholo. Stop: Ctrl+C.

## Code ko step by step padho
1. `from flask import ...` toolbox se tools lata hai.
2. `app = Flask(__name__)` application banata hai.
3. generate_password_hash password ka verification hash banata hai; check_password_hash match karta hai; session signed cookie se login yaad rakhta hai; logout session clear karta hai.
4. `templates/index.html` browser ka structure hai. Jinja variables ko HTML mein safely escape karta hai.
5. `app.run()` local development server start karta hai.

## Experiment: input aur expected output
learner / demo-pass-123 -> Private area

## Common errors
- ModuleNotFoundError: requirements install karo, wahi Python interpreter use karo.
- Address already in use: purana server Ctrl+C se band karo.
- 400: form ka data galat hai; 401: login required ya wrong credentials; 404: URL ya record nahi mila.

## Tests
Windows: `.\.venv\Scripts\python.exe -m unittest -v`
Ubuntu: `.venv/bin/python -m unittest -v`
Test client bina browser HTTP requests simulate karta hai. Expected: OK. Is delivery mein Flask install nahi ho saka, isliye runtime tests pending hain.

## Beginner to advanced
Pehle home route run karo. Phir sample data badlo. Agla upgrade: Database users aur CSRF protection add karo. Production se pehle CSRF, authorization, deployment configuration aur security review chahiye. Ye local demo hai; public internet par expose mat karo. Login demo credentials real accounts ke liye nahi hain.

## Interview
Q: GET aur POST mein difference? A: GET data retrieve karta hai; POST data submit ya change karne ke liye use hota hai.
Q: Template kya hai? A: HTML ka reusable pattern jisme server data bhar sakta hai.
Q: password hashing aur session ka use kahan hai? A: Upar code aur experiment ko apne words mein explain karo.

## Independent rebuild
Blank folder mein app banao, ek route likho, template jodo, phir sample flow bina original code dekhe implement karo. Database users aur CSRF protection add karo. Test likhkar result compare karo.
