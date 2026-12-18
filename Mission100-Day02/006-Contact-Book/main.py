import json
from pathlib import Path

def load(path):
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}

def add(contacts, name, phone):
    name = name.strip()
    if not name or not phone.isdigit():
        raise ValueError('Name and numeric phone required')
    contacts[name] = phone

def save(path, contacts):
    path.write_text(json.dumps(contacts, indent=2), encoding='utf-8')

def main():
    path = Path(__file__).with_name('contacts.json')
    contacts = load(path)
    add(contacts, 'Asha', '1234567890')
    save(path, contacts)
    print('Asha:', contacts['Asha'])

if __name__ == '__main__':
    main()
