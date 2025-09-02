# 📘 Notes 07 – Functions are Objects Too

- Functions are first-class objects in Python.
- They have:
  - `__dict__` for attributes
  - `__closure__` for captured variables
  - `__code__` for bytecode
  - `__defaults__` for default arguments

✅ Functions can carry both **state via closure** and **extra metadata via attributes**.
