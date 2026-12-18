import secrets
import string

def generate(length=16):
    if length < 4:
        raise ValueError('Minimum length is 4')
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, '!@#$%']
    chars = [secrets.choice(group) for group in groups]
    chars += [secrets.choice(''.join(groups)) for _ in range(length-4)]
    secrets.SystemRandom().shuffle(chars)
    return ''.join(chars)

def main():
    print(generate(16))

if __name__ == '__main__':
    main()
