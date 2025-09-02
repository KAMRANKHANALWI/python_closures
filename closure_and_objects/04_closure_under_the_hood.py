# Closures under the hood

def outer():
    x = 42
    def inner():
        return x
    return inner

f = outer()

print("Closure object:", f.__closure__)
print("Cell contents:", f.__closure__[0].cell_contents)
