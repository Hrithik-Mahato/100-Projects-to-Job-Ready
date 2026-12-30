import json
from pathlib import Path

from collections import deque


def solve(data):
    degree = {task: 0 for task in data}
    next_tasks = {task: [] for task in data}
    for task, requirements in data.items():
        for req in set(requirements):
            if req not in data:
                raise ValueError('Unknown prerequisite: ' + req)
            degree[task] += 1
            next_tasks[req].append(task)
    ready = deque(task for task in data if degree[task] == 0)
    order = []
    while ready:
        task = ready.popleft()
        order.append(task)
        for child in next_tasks[task]:
            degree[child] -= 1
            if degree[child] == 0:
                ready.append(child)
    if len(order) != len(data):
        raise ValueError('Dependency cycle')
    return order

if __name__ == "__main__":
    import sys
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.json")
    print(json.dumps(solve(json.loads(path.read_text())), indent=2))
