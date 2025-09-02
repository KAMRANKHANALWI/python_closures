# 📘 Notes 04 – Closures Under the Hood

Closures aren’t magic — they store variables in `__closure__`.

- `f.__closure__` → tuple of cell objects.
- Each `cell` holds one captured variable.
- Access with `.cell_contents`.

✅ Proof that closures = function + backpack 🎒 of remembered variables.
