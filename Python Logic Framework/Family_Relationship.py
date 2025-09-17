from kanren import run, var, fact, Relation, conde

male = Relation()
female = Relation()
parent = Relation()

fact(male, "a")
fact(male, "c")
fact(male, "e")
fact(female, "b")
fact(female, "d")
fact(female, "g")
fact(female, "f")

fact(parent, "a", "c")
fact(parent, "a", "d")
fact(parent, "b", "c")
fact(parent, "b", "d")
fact(parent, "c", "g")
fact(parent, "d", "f")
fact(parent, "e", "f")

def father(x, y):
    return conde(
        (parent(x, y), male(x))
    )

def mother(x, y):
    return conde(
        (parent(x, y), female(x))
    )

def grandfather(x, y):
    z = var()
    return conde(
        (parent(x, z), parent(z, y), male(x))
    )

def grandmother(x, y):
    z = var()
    return conde(
        (parent(x, z), parent(z, y), female(x))
    )

def sibling(x, y):
    z = var()
    return conde(
        (parent(z, x), parent(z, y))
    )

x = var()

print("Who is the father of 'c'?")
print(run(1, x, father(x, 'c')))

print("\nWho is the mother of 'd'?")
print(run(1, x, mother(x, 'd')))

print("\nWho is the grandfather of 'g'?")
print(run(1, x, grandfather(x, 'g')))

print("\nWho is the grandmother of 'f'?")
print(run(1, x, grandmother(x, 'f')))

print("\nWho are the siblings of 'd'?")
print(run(1, x, sibling('d', x)))

print("\nWho are all the parents of 'c'?")
print(run(2, x, parent(x, 'c')))
