import json
from pathlib import Path

def insertion(values):
    a = list(values)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(values):
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    left, right = merge_sort(values[:mid]), merge_sort(values[mid:])
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


def solve(data):
    return {'insertion': insertion(data), 'merge': merge_sort(data)}

if __name__ == "__main__":
    import sys
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.json")
    print(json.dumps(solve(json.loads(path.read_text())), indent=2))
