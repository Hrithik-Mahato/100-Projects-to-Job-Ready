import argparse
from pathlib import Path
import pandas as pd

def analyze(df):
    if (df.amount < 0).any():
        raise ValueError('Negative amount')
    totals = df.groupby('customer', as_index=False).amount.sum()
    totals['segment'] = totals.amount.map(lambda x: 'High' if x >= 1000 else 'Standard')
    return totals

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=str(Path(__file__).with_name('sample.csv')))
    parser.add_argument('--output', default='report.csv')
    args = parser.parse_args()
    result = analyze(pd.read_csv(args.input))
    result.to_csv(args.output, index=False)
    print(result.to_csv(index=False), end='')
