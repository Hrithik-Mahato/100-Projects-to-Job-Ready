def add_expense(expenses, name, amount):
    if not name.strip() or amount <= 0: raise ValueError('Invalid expense')
    expenses.append((name.strip(), amount))

def total(expenses):
    return sum(amount for name, amount in expenses)


def main():
    expenses = []
    while True:
        name = input('Expense name (blank to finish): ').strip()
        if not name: break
        try:
            add_expense(expenses, name, int(input('Amount INR: ')))
        except ValueError as error:
            print('Error:', error)
    for name, amount in expenses:
        print(f'{name}: {amount}')
    print('Total INR:', total(expenses))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Error:", error)
