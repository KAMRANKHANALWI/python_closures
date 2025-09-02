# Classes and Objects Basics

class Counter:
    def __init__(self):
        self.count = 0  # instance variable

    def inc(self):
        self.count += 1
        return self.count

    def reset(self):
        self.count = 0

c1 = Counter()
print("c1:", c1.inc(), c1.inc())
print("c1 dict:", c1.__dict__)

c2 = Counter()
print("c2:", c2.inc())
