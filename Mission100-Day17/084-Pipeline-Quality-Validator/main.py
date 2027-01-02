import csv, json

def run(source, output):
    good, bad, seen = [], [], set()
    with source.open(newline='') as f:
        reader = csv.DictReader(f)
        if not {'id','email'}.issubset(reader.fieldnames or []):
            raise ValueError('Missing columns')
        for row in reader:
            key, email = (row['id'] or '').strip(), (row['email'] or '').strip()
            reason = 'missing ID' if not key else 'duplicate ID' if key in seen else 'invalid email' if email.count('@') != 1 or not all(email.split('@')) else ''
            if reason:
                bad.append({'row':row,'reason':reason})
            else:
                seen.add(key)
                good.append({'id':key,'email':email})
    for name, rows in [('accepted',good),('rejected',bad)]:
        (output / (name+'.json')).write_text(json.dumps(rows, indent=2))
    return {'accepted':len(good),'rejected':len(bad)}

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).with_name('sample.csv'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(run(args.source, args.output), indent=2, sort_keys=True))
