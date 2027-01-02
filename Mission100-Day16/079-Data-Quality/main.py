import argparse
from pathlib import Path
import pandas as pd

def analyze(df):
    if len(df.columns) == 0:
        raise ValueError('No columns')
    return pd.DataFrame({'metric':['rows','missing_cells','duplicate_rows'], 'count':[len(df), int(df.isna().sum().sum()), int(df.duplicated().sum())]})

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=str(Path(__file__).with_name('sample.csv')))
    parser.add_argument('--output', default='report.csv')
    args = parser.parse_args()
    result = analyze(pd.read_csv(args.input))
    result.to_csv(args.output, index=False)
    print(result.to_csv(index=False), end='')
