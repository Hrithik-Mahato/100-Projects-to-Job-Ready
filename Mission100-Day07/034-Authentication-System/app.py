from flask import Flask, render_template, request, redirect, abort, session
from pathlib import Path
import os, secrets
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)

from werkzeug.security import generate_password_hash, check_password_hash
password_hash = generate_password_hash('demo-pass-123')
@app.route('/', methods=['GET','POST'])
def home():
    if request.method == 'POST':
        if request.form.get('username') != 'learner' or not check_password_hash(password_hash,request.form.get('password','')):
            abort(401)
        session.clear()
        session['user']='learner'
        return redirect('/private')
    return render_template('index.html',title='Login')

@app.get('/private')
def private():
    if not session.get('user'): abort(401)
    return render_template('index.html',title='Private area', logged=True)

@app.post('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
