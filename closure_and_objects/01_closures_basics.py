# Closures Basics

def outer():
    x = 10
    def inner():
        return x
    return inner

f = outer()
print("Basic closure:", f())  # 10


# Counter with closure using nonlocal
def counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = counter()
print("Counter closure:", c(), c(), c())  # 1 2 3


# Counter using list (mutable hack)
def counter_list():
    count = [0]
    def inc():
        count[0] += 1
        return count[0]
    return inc

c2 = counter_list()
print("Counter with list:", c2(), c2())  # 1 2
