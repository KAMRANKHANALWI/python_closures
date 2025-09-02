# Closures vs Objects

def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c1 = make_counter()
c2 = make_counter()

print("Closure counters:", c1(), c1(), c2())


class Counter:
    def __init__(self):
        self.count = 0
    def inc(self):
        self.count += 1
        return self.count

o1 = Counter()
o2 = Counter()

print("Object counters:", o1.inc(), o1.inc(), o2.inc())

print("Closure memory:", c1.__closure__[0].cell_contents)
print("Object memory:", o1.__dict__)
