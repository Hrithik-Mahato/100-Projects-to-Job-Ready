import json
from pathlib import Path

def delivery_fee(total):
    if type(total) is not int or total < 0:
        raise ValueError('Use non-negative integer rupees')
    return 0 if total >= 500 else 40


def checkout(total, pay):
    amount = total + delivery_fee(total)
    if not pay(amount):
        return {'status': 'declined', 'amount': amount}
    return {'status': 'paid', 'amount': amount}


def solve(data):
    # Fake payment provider: no real money is transferred.
    return checkout(data['total'], lambda amount: data['approved'])

if __name__ == "__main__":
    import sys
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.json")
    print(json.dumps(solve(json.loads(path.read_text())), indent=2))
