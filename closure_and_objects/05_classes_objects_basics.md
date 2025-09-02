# 📘 Notes 05 – Classes & Objects Basics

- `__init__` = constructor (initializes state).
- `self.count` = instance variable (stored in object’s `__dict__`).
- `inc(self)` = member function that modifies state.

Each object has its own state:
- `c1.__dict__` → {'count': 2}
- `c2.__dict__` → {'count': 1}
