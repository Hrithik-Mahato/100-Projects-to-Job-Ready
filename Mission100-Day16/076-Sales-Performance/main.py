import argparse
from pathlib import Path
import pandas as pd

def analyze(df):
    if (df[['quantity','price']] < 0).any().any():
        raise ValueError('Negative sales')
    df = df.assign(revenue=df.quantity * df.price)
    return df.groupby('category', as_index=False).revenue.sum().sort_values('category')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=str(Path(__file__).with_name('sample.csv')))
    parser.add_argument('--output', default='report.csv')
    args = parser.parse_args()
    result = analyze(pd.read_csv(args.input))
    result.to_csv(args.output, index=False)
    print(result.to_csv(index=False), end='')
