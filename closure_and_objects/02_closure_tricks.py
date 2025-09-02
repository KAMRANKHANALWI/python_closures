# Closure Tricks: return inc vs return inc()

def counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c = counter()
print("Using return inc:", c(), c(), c())  # 1 2 3


def counter_wrong():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc()  # immediately executes

c2 = counter_wrong()
print("Using return inc():", c2)  # just a number


# Secret password closure
def secret_password():
    pwd = "1234"
    def check(user_input):
        return user_input == pwd
    return check

auth = secret_password()
print("Password check:", auth("1234"), auth("9999"))
