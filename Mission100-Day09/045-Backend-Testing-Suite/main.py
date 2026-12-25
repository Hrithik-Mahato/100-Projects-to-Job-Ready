class Booking:
    def __init__(self, seats):
        if type(seats) is not int or seats<0: raise ValueError("invalid seats")
        self.seats=seats
    def reserve(self, count):
        if type(count) is not int or count<=0: return 400
        if count>self.seats: return 409
        self.seats-=count
        return 201

def demo():
    return Booking(5).reserve(3)

if __name__ == "__main__":
    print(demo())
