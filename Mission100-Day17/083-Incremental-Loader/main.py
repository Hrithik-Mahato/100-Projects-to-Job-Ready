import json, sqlite3

def run(source, output):
    events = json.loads(source.read_text())
    for event in events:
        if not isinstance(event['id'], str) or not event['id'].strip():
            raise ValueError('Invalid event ID')
    with sqlite3.connect(output / 'events.db') as db:
        db.execute('CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY, message TEXT NOT NULL)')
        before = db.total_changes
        db.executemany('INSERT INTO events VALUES (?, ?) ON CONFLICT(id) DO NOTHING', [(e['id'], e['message']) for e in events])
        return {'inserted': db.total_changes-before, 'total': db.execute('SELECT COUNT(*) FROM events').fetchone()[0]}

if __name__ == '__main__':
    import argparse, json
    from pathlib import Path
    parser = argparse.ArgumentParser()
    parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).with_name('sample.json'))
    parser.add_argument('--output', type=Path, default=Path('output'))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    print(json.dumps(run(args.source, args.output), indent=2, sort_keys=True))
