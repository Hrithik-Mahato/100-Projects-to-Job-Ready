import json
from pathlib import Path

class Editor:
    def __init__(self):
        self.text = ''
        self.past = []
        self.future = []

    def write(self, text):
        self.past.append(self.text)
        self.text = text
        self.future.clear()

    def undo(self):
        if self.past:
            self.future.append(self.text)
            self.text = self.past.pop()

    def redo(self):
        if self.future:
            self.past.append(self.text)
            self.text = self.future.pop()


def solve(data):
    editor = Editor()
    history = []
    for action in data:
        op = action['op']
        if op == 'write': editor.write(action['text'])
        elif op == 'undo': editor.undo()
        elif op == 'redo': editor.redo()
        else: raise ValueError('Unknown operation')
        history.append(editor.text)
    return history

if __name__ == "__main__":
    import sys
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("sample.json")
    print(json.dumps(solve(json.loads(path.read_text())), indent=2))
