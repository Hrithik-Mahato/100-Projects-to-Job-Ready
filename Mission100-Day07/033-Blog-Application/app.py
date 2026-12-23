from flask import Flask, render_template, request, redirect, abort, session
from pathlib import Path
import os, secrets
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)
import sqlite3
from contextlib import contextmanager
app.config['DATABASE']=str(Path(__file__).with_name('data.db'))
@contextmanager
def db():
    con=sqlite3.connect(app.config['DATABASE'])
    try:
        with con:
            con.execute('CREATE TABLE IF NOT EXISTS records(id INTEGER PRIMARY KEY,text TEXT NOT NULL)')
            yield con
    finally:
        con.close()

@app.route('/', methods=['GET', 'POST'])
def home():
    with db() as con:
        if request.method == 'POST':
            text = request.form.get('text','').strip()
            if not text or len(text)>500: abort(400)
            con.execute('INSERT INTO records(text) VALUES (?)',(text,))
            return redirect('/')
        rows = con.execute('SELECT id,text FROM records ORDER BY id').fetchall()
    return render_template('index.html', title='Blog', items=rows)

@app.post('/edit/<int:id>')
def edit(id):
    text=request.form.get('text','').strip()
    if not text or len(text)>500: abort(400)
    with db() as con:
        if not con.execute('UPDATE records SET text=? WHERE id=?',(text,id)).rowcount: abort(404)
    return redirect('/')

@app.post('/delete/<int:id>')
def delete(id):
    with db() as con:
        if not con.execute('DELETE FROM records WHERE id=?',(id,)).rowcount: abort(404)
    return redirect('/')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
