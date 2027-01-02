import argparse
from pathlib import Path
import pandas as pd

def analyze(df):
    if not df.marks.between(0,100).all():
        raise ValueError('Marks must be 0 to 100')
    df = df.assign(passed=df.marks >= 40)
    return df.groupby('subject', as_index=False).agg(average=('marks','mean'), pass_rate=('passed','mean'))

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', nargs='?', default=str(Path(__file__).with_name('sample.csv')))
    parser.add_argument('--output', default='report.csv')
    args = parser.parse_args()
    result = analyze(pd.read_csv(args.input))
    result.to_csv(args.output, index=False)
    print(result.to_csv(index=False), end='')
