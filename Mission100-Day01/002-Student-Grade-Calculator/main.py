def grade(marks):
    if not 0 <= marks <= 100: raise ValueError('Marks must be 0 to 100')
    if marks >= 90: return 'A'
    if marks >= 75: return 'B'
    if marks >= 60: return 'C'
    if marks >= 40: return 'D'
    return 'F'


def main():
    marks = int(input('Marks: '))
    print('Grade:', grade(marks))


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print("Error:", error)
