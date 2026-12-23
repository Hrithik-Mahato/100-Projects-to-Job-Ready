from flask import Flask, render_template, request, redirect, abort, session
from pathlib import Path
import os, secrets
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)

@app.get('/')
def home():
    return render_template('index.html', title='Welcome', items=['Python', 'Flask'])

@app.get('/about')
def about():
    return render_template('index.html', title='About', items=['Learning Flask'])

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
