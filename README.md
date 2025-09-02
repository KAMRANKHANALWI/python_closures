# Python Closures & Objects

This repo contains everything I learned about closures and objects in Python. The code examples are organized in numbered modules (01-08) with corresponding notes, but here's the complete learning guide in one place.

## Repository Structure

```
01_closures_basics/       # Basic closure concepts and counter patterns
02_closure_tricks/        # Function factories and common pitfalls
03_closure_state/         # Independent state containers
04_closure_under_the_hood/ # Memory model and __closure__ introspection
05_classes_objects_basics/ # Traditional OOP fundamentals
06_closures_vs_objects/   # Side-by-side comparison
07_functions_are_objects/ # Function attributes and metadata
08_closures_as_classes/   # Advanced closure patterns
```

## What is a Closure?

A **closure** is a function that remembers variables from outside its own scope, even after the outer function has finished running.

```python
def outer():
    x = 10
    def inner():
        return x  # remembers x from outer()
    return inner

f = outer()
print(f())  # 10 - still remembers x!
```

Think of it as a function with a "memory backpack" 🎒.

## Counter Example

```python
def counter():
    count = 0
    def inc():
        nonlocal count  # important!
        count += 1
        return count
    return inc

c = counter()
print(c())  # 1
print(c())  # 2

c2 = counter()
print(c2())  # 1 (independent state)
```

## Function Factory Pattern

```python
def make_multiplier(n):
    def multiply(x):
        return x * n
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print(double(5))  # 10
print(triple(5))  # 15
```

## How Closures Work Internally

```python
def outer():
    x = 42
    def inner():
        return x
    return inner

f = outer()
print(f.__closure__[0].cell_contents)  # 42
```

Python stores closure variables in "cell" objects inside `__closure__`.

## Objects Do the Same Thing

```python
class Counter:
    def __init__(self):
        self.count = 0

    def inc(self):
        self.count += 1
        return self.count

c = Counter()
print(c.__dict__)  # {'count': 0}
```

## Closures vs Objects

Same functionality, different approaches:

| Feature       | Closure                     | Object                           |
| ------------- | --------------------------- | -------------------------------- |
| State storage | `__closure__` (cells)       | `__dict__` (dictionary)          |
| Best for      | Simple state + one function | Multiple methods + complex state |
| Memory        | Lightweight                 | More overhead                    |

## Functions Are Objects Too

```python
def greet(name):
    return f"Hello {name}"

greet.language = "English"  # functions can have attributes
print(greet.__dict__)  # {'language': 'English'}
```

## When to Use What

**Use closures when:**

- Simple state with one main function
- Function factories
- Callback functions that need memory

**Use classes when:**

- Multiple related methods
- Complex state
- Need inheritance

## Key Takeaways

1. **Closures = function + memory backpack**
2. **Use `nonlocal` to modify captured variables**
3. **Each closure has independent state**
4. **Objects store state in `__dict__`, closures in `__closure__`**
5. **Both solve the same problem: bundling data + behavior**

Run the numbered examples in the repo folders to see these concepts in action!

---

## 💡 The Big Picture

Understanding closures isn't just about Python syntax - it's about seeing how **state and behavior** can be combined in elegant ways. Once you get it, you'll start noticing closure patterns everywhere: React hooks, JavaScript callbacks, decorators, and even how your brain "closes over" memories while making decisions.

**The beautiful truth:** Functions and objects are just two different ways of doing the same thing. Master both, and you'll write cleaner, more Pythonic code.

---

_"In Python, everything is an object... including the functions that create objects."_ ✨
