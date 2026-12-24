from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import json
app = FastAPI()
import sqlite3
import os
DB = Path(os.getenv('EXPENSE_DB', str(Path(__file__).with_name('expenses.db'))))
class Expense(BaseModel):
    category: str = Field(min_length=1)
    paise: int = Field(gt=0, strict=True)
def query(sql, params=()):
    from contextlib import closing
    with closing(sqlite3.connect(DB)) as conn, conn:
        conn.execute('CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY, category TEXT, paise INTEGER)')
        return conn.execute(sql, params).fetchall()
@app.post('/expenses', status_code=201)
def create(expense: Expense):
    query('INSERT INTO expenses(category,paise) VALUES (?,?)', (expense.category,expense.paise))
    return expense
@app.get('/expenses')
def listing():
    return [{'id':i,'category':c,'paise':p} for i,c,p in query('SELECT * FROM expenses ORDER BY id')]
@app.get('/summary')
def summary():
    return {'total_paise':query('SELECT COALESCE(SUM(paise),0) FROM expenses')[0][0]}
