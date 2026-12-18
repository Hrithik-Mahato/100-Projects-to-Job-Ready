import json
from pathlib import Path

def load(path):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}

def save(path, stock):
    path.write_text(json.dumps(stock, indent=2), encoding='utf-8')

def set_stock(stock, item, quantity):
    if not item.strip() or type(quantity) is not int or quantity < 0:
        raise ValueError('Valid item and nonnegative integer required')
    stock[item] = quantity

def sell(stock, item, quantity):
    if type(quantity) is not int or quantity <= 0 or stock.get(item, 0) < quantity:
        raise ValueError('Invalid sale or insufficient stock')
    stock[item] -= quantity

def delete(stock, item):
    del stock[item]

def main():
    path = Path(__file__).with_name('inventory.json')
    stock = load(path)
    set_stock(stock, 'Pen', 10)
    sell(stock, 'Pen', 3)
    save(path, stock)
    print('Pen stock:', stock['Pen'])

if __name__ == '__main__':
    main()
