import csv, json

def run(source, output):
    orders = json.loads(source.read_text())
    rows = []
    for order in orders:
        for item in order['items']:
            qty = item['quantity']
            if type(qty) is not int or qty <= 0:
                raise ValueError('Invalid quantity')
            rows.append({'order_id': order['id'], 'product': item['product'], 'quantity': qty})
    with (output / 'items.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['order_id','product','quantity'])
        writer.writeheader()
        writer.writerows(rows)
    return rows

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).with_name('sample.json'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(run(args.source, args.output), indent=2, sort_keys=True))
