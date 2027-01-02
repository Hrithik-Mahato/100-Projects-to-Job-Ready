import argparse
from pathlib import Path
import pandas as pd

import sqlite3

def analyze(df):
    if (df.amount < 0).any() or not df.status.isin(['paid','cancelled']).all():
        raise ValueError('Invalid order')
    with sqlite3.connect(':memory:') as db:
        df.to_sql('orders', db, index=False)
        return pd.read_sql_query("SELECT day, COUNT(*) AS orders, SUM(amount) AS revenue FROM orders WHERE status = 'paid' GROUP BY day ORDER BY day", db)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=str(Path(__file__).with_name('sample.csv')))
    parser.add_argument('--output', default='report.csv')
    args = parser.parse_args()
    result = analyze(pd.read_csv(args.input))
    result.to_csv(args.output, index=False)
    print(result.to_csv(index=False), end='')
