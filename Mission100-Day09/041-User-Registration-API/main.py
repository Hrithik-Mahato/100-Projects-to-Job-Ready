import re
class Registry:
    def __init__(self):
        self.users = set()
    def register(self, email):
        if not isinstance(email, str): return 400
        email = email.strip().lower()
        if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email): return 400
        if email in self.users: return 409
        self.users.add(email)
        return 201

def demo():
    return Registry().register("a@example.org")

if __name__ == "__main__":
    print(demo())
