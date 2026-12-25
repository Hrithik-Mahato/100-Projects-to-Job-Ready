import secrets, time
class Tokens:
    def __init__(self, clock=time.monotonic):
        self.clock=clock
        self.records={}
    def issue(self, user, ttl=60):
        if ttl <= 0: raise ValueError("ttl must be positive")
        token=secrets.token_urlsafe(32)
        self.records[token]=(user,self.clock()+ttl)
        return token
    def authenticate(self, token):
        record=self.records.get(token)
        if record and self.clock()<record[1]: return record[0]
        self.records.pop(token,None)
        return None
    def revoke(self, token):
        self.records.pop(token,None)

def demo():
    return (lambda t: t.authenticate(t.issue("learner")))(Tokens())

if __name__ == "__main__":
    print(demo())
