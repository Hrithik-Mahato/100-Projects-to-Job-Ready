import csv, json, os, tempfile

def extract(source):
    with source.open(newline='') as f:
        return list(csv.DictReader(f))

def transform(rows):
    totals = {}
    for row in rows:
        minutes = int(row['minutes'])
        team = row['team'].strip()
        if minutes < 0 or not team:
            raise ValueError('Invalid support record')
        totals[team] = totals.get(team, 0) + minutes
    return totals

def run(source, output):
    report = transform(extract(source))
    with tempfile.NamedTemporaryFile(mode='w', dir=output, delete=False) as f:
        temp = f.name
        try:
            json.dump(report, f, indent=2)
            f.close()
            os.replace(temp, output / 'report.json')
        finally:
            if os.path.exists(temp):
                os.unlink(temp)
    return report

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).with_name('sample.csv'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(run(args.source, args.output), indent=2, sort_keys=True))
