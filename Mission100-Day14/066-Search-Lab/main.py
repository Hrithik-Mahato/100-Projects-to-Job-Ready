import json
from pathlib import Path

def linear(values, target):
    for i, value in enumerate(values):
        if value == target:
            return i
    return -1


def binary(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def solve(data):
    values, target = data['values'], data['target']
    if values != sorted(values):
        raise ValueError('Binary search needs sorted input')
    return {'linear': linear(values, target), 'binary': binary(values, target)}

if __name__ == "__main__":
    import sys
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.json")
    print(json.dumps(solve(json.loads(path.read_text())), indent=2))
