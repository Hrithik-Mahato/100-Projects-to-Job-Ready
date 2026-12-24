from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from pathlib import Path
import json
app = FastAPI()
class Product(BaseModel):
    name: str = Field(min_length=1)
    stock: int = Field(ge=0, strict=True)
class Sale(BaseModel):
    quantity: int = Field(gt=0, strict=True)
items = {}
@app.post('/products', status_code=201)
def create(product: Product):
    if product.name in items: raise HTTPException(409, 'Already exists')
    items[product.name] = product.stock
    return product
@app.get('/products')
def listing(): return items
@app.post('/products/{name}/sell')
def sell(name: str, sale: Sale):
    if name not in items: raise HTTPException(404, 'Not found')
    if items[name] < sale.quantity: raise HTTPException(409, 'Insufficient stock')
    items[name] -= sale.quantity
    return {'stock': items[name]}
