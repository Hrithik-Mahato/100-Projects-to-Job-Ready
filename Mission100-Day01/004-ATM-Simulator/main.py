def transact(balance, action, amount):
    if balance < 0 or amount <= 0: raise ValueError('Invalid balance or amount')
    if action == 'deposit': return balance + amount
    if action == 'withdraw':
        if amount > balance: raise ValueError('Insufficient funds')
        return balance - amount
    raise ValueError('Unknown action')


def main():
    balance = 1000
    while True:
        action = input('deposit/withdraw/balance/exit: ').strip().lower()
        if action == 'exit': break
        if action == 'balance':
            print('Balance:', balance)
            continue
        try:
            balance = transact(balance, action, int(input('Amount INR: ')))
            print('Balance:', balance)
        except ValueError as error:
            print('Error:', error)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Error:", error)
