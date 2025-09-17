from kanren import Relation, facts, run, var

# Define relation bike(name, price)
bike = Relation()

# Add bike facts
facts(bike,
      ('ktm', 200000),
      ('royal_enfield', 250000),
      ('honda', 150000),
      ('hero', 100000),
      ('bajaj', 120000),
      ('tvs', 100000))

# Helper to check relation
def cheaper_than(b1, b2):
    p1, p2 = var(), var()
    result = run(1, (p1, p2), (bike(b1, p1), bike(b2, p2)))
    return bool(result and result[0][0] < result[0][1])

def costlier_than(b1, b2):
    p1, p2 = var(), var()
    result = run(1, (p1, p2), (bike(b1, p1), bike(b2, p2)))
    return bool(result and result[0][0] > result[0][1])

def same_price(b1, b2):
    p1, p2 = var(), var()
    result = run(1, (p1, p2), (bike(b1, p1), bike(b2, p2)))
    return bool(result and result[0][0] == result[0][1])

# Example usage (all True/False)
print("Is ktm cheaper than royal_enfield? ->", cheaper_than('ktm', 'royal_enfield'))
print("Is royal_enfield costlier than honda? ->", costlier_than('royal_enfield', 'honda'))
print("Does hero have same price as tvs? ->", same_price('hero', 'tvs'))
