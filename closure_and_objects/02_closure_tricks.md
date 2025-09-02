# 📘 Notes 02 – Closure Tricks & Function Factory

## 🔹 Why do we call twice?
- `counter()` → runs outer function, returns `inc` (the closure).
- `c()` → runs the closure, using remembered `count`.

...

## 🔑 Takeaway
- Use `return inc` (function factory pattern).
- Avoid `return inc()` unless you only want one immediate result.
