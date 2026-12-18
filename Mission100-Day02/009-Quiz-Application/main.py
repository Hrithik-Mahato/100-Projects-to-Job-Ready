import json
from pathlib import Path

def score(questions, answers):
    if len(questions) != len(answers):
        raise ValueError('Answer count mismatch')
    return sum(q['answer'].strip().casefold() == a.strip().casefold() for q,a in zip(questions, answers))

def main():
    questions = json.loads(Path(__file__).with_name('questions.json').read_text(encoding='utf-8'))
    answers = [input(q['question']+' ') for q in questions]
    print(f'Score: {score(questions, answers)}/{len(questions)}')

if __name__ == '__main__':
    main()
