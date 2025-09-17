from kanren import Relation, facts, run, var

# Define relation calculate(op, x, y, result)
calculate = Relation()

# Add only the facts you want (no huge loops)
facts(calculate,
      ("add", 3, 4, 7),
      ("sub", 10, 5, 5),
      ("mul", 6, 2, 12),
      ("div", 8, 2, 4),
      ("mod", 9, 4, 1),
      ("pow", 2, 3, 8),
      ("sqrt", 9, 3),
      ("abs", -7, 7),
      ("max", 5, 8, 8),
      ("min", 5, 8, 5)
)

# Helper to check fact exists (True/False)
def check(op, x, y=None, result=None):
    r = var()
    if y is not None:  # binary operations
        q = run(1, r, calculate(op, x, y, r))
    else:  # unary operations like sqrt, abs
        q = run(1, r, calculate(op, x, r))
    return bool(q and q[0] == result)

# Example usage
print("Is 3 + 4 = 7 ? ->", check("add", 3, 4, 7))
print("Is 10 - 5 = 4 ? ->", check("sub", 10, 5, 4))
print("Is 8 / 2 = 4 ? ->", check("div", 8, 2, 4))
print("Is sqrt(9) = 3 ? ->", check("sqrt", 9, result=3))
print("Is abs(-7) = 7 ? ->", check("abs", -7, result=7))
