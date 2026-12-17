def calculate(a, op, b):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/':
        if b == 0: raise ValueError('Cannot divide by zero')
        return a / b
    raise ValueError('Unknown operator')


def main():
    a = float(input('First number: '))
    op = input('Operator (+ - * /): ')
    b = float(input('Second number: '))
    print(f'Result: {calculate(a, op, b):g}')


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Error:", error)
