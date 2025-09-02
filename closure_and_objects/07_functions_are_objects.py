# Functions are objects too

def greet(name):
    return f"Hello {name}"

# Attach attributes
greet.lang = "English"
greet.version = 1.0

print("Attributes:", greet.__dict__)


# Function with closure + attributes
def outer():
    x = 99
    def inner():
        return x
    inner.tag = "closure function"
    return inner

f = outer()
print("Closure cell:", f.__closure__[0].cell_contents)
print("Custom attribute:", f.tag)
