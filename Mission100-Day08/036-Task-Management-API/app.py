from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import json
app = FastAPI()
class Task(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    done: bool = False

items = {}
next_id = 1
@app.get('/tasks')
def listing():
    return items
@app.post('/tasks', status_code=201)
def create(task: Task):
    global next_id
    key = next_id
    next_id += 1
    items[key] = task.model_dump()
    return {'id': key, **items[key]}
@app.get('/tasks/{key}')
def read(key: int):
    if key not in items: raise HTTPException(404, 'Task not found')
    return items[key]
@app.put('/tasks/{key}')
def update(key: int, task: Task):
    read(key)
    items[key] = task.model_dump()
    return items[key]
@app.delete('/tasks/{key}', status_code=204)
def delete(key: int):
    read(key)
    del items[key]
