from flask import Flask, render_template, request, redirect, abort, session
from pathlib import Path
import os, secrets
app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET_KEY') or secrets.token_hex(32)

feedback = []
@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        message = request.form.get('message', '').strip()
        if not message or len(message) > 500:
            abort(400)
        feedback.append(message)
        return redirect('/')
    return render_template('index.html', title='Feedback', items=feedback)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
