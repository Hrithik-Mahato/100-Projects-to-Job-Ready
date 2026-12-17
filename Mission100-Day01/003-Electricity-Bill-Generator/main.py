def bill(units):
    if units < 0: raise ValueError('Units cannot be negative')
    if units <= 100: return units * 5
    if units <= 200: return 500 + (units - 100) * 7
    return 1200 + (units - 200) * 10


def main():
    units = int(input('Units: '))
    print('Bill INR:', bill(units))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Error:", error)
