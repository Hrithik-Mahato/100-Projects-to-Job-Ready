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
            con.execute('CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT NOT NULL,marks INTEGER CHECK(marks BETWEEN 0 AND 100))')
            yield con
    finally:
        con.close()

@app.route('/',methods=['GET','POST'])
def home():
    with db() as con:
        if request.method == 'POST':
            name=request.form.get('name','').strip()
            try: marks=int(request.form.get('marks',''))
            except ValueError: abort(400)
            if not name or len(name)>100 or not 0<=marks<=100: abort(400)
            con.execute('INSERT INTO students(name,marks) VALUES (?,?)',(name,marks))
            return redirect('/')
        rows=con.execute('SELECT name,marks FROM students ORDER BY marks DESC').fetchall()
        avg=con.execute('SELECT AVG(marks) FROM students').fetchone()[0]
    return render_template('index.html',title='Students',items=rows,avg=avg)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
