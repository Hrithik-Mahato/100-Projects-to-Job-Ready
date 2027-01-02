import csv, sqlite3
from pathlib import Path

def run(source, output):
    rows = []
    with open(source, newline='') as f:
        for row in csv.DictReader(f):
            name = row['product'].strip().title()
            qty = int(row['quantity'])
            if not name or qty < 0:
                raise ValueError('Invalid product or quantity')
            rows.append((name, qty))
    with sqlite3.connect(output / 'sales.db') as db:
        db.execute('CREATE TABLE IF NOT EXISTS sales(product TEXT, quantity INTEGER)')
        db.execute('DELETE FROM sales')
        db.executemany('INSERT INTO sales VALUES (?, ?)', rows)
        return dict(db.execute('SELECT product, SUM(quantity) FROM sales GROUP BY product'))

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).with_name('sample.csv'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(run(args.source, args.output), indent=2, sort_keys=True))
