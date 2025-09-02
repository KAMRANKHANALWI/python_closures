# Re-implementing Classes with Closures

def make_counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    def reset():
        nonlocal count
        count = 0
    # mimic object
    obj = lambda: None
    obj.inc = inc
    obj.reset = reset
    return obj

c = make_counter()
print("Closure as object:", c.inc(), c.inc())
c.reset()
print("After reset:", c.inc())
