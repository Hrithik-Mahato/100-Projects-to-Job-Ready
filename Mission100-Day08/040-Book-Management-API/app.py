from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import json
app = FastAPI()
from fastapi import Query
class Book(BaseModel):
    id: int
    title: str
    author: str
books = [Book(**b) for b in json.loads(Path(__file__).with_name('sample.json').read_text())]
@app.get('/books', response_model=list[Book])
def listing(q: str = '', offset: int = Query(0,ge=0), limit: int = Query(10,ge=1,le=50)):
    matches = [b for b in books if q.lower() in (b.title+' '+b.author).lower()]
    return matches[offset:offset+limit]
@app.get('/books/{key}', response_model=Book)
def read(key: int):
    for book in books:
        if book.id == key: return book
    raise HTTPException(404,'Book not found')
