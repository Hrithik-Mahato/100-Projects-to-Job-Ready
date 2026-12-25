PERMISSIONS={"admin":{"read","write","delete"},"editor":{"read","write"},"viewer":{"read"}}
def allowed(role, action):
    return action in PERMISSIONS.get(role,set())
def authorize(role, action):
    if role is None: return 401
    return 200 if allowed(role,action) else 403

def demo():
    return authorize("viewer","delete")

if __name__ == "__main__":
    print(demo())
