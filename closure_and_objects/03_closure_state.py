# Closure as state (like React useState)

def counter():
    count = 0
    def inc():
        nonlocal count
        count += 1
        return count
    return inc

c1 = counter()
c2 = counter()
print("c1:", c1(), c1())
print("c2:", c2())  # independent


def secret_password():
    pwd = "1234"
    def check(user_input):
        return user_input == pwd
    return check

auth = secret_password()
print("Auth check:", auth("1234"), auth("9999"))
