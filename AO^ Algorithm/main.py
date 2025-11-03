class Node:
    def __init__(self, name):
        self.name = name
        self.children = []   # List of (list of child nodes, cost)
        self.heuristic = 0
        self.f_value = 0
        self.solved = False

def ao_star(node):
    print(f"Expanding node: {node.name}")
    if not node.children:
        node.f_value = node.heuristic
        return node.f_value

    # Calculate f for each AND/OR set
    costs = []
    for child_set, cost in node.children:
        total = cost
        for child in child_set:
            total += ao_star(child)
        costs.append(total)

    # Select the minimum cost
    node.f_value = min(costs)
    node.solved = True
    return node.f_value


# Example graph from common AO* problem
A = Node('A')
B = Node('B')
C = Node('C')
D = Node('D')
E = Node('E')
F = Node('F')

# Heuristic values (estimated costs to goal)
A.heuristic = 10
B.heuristic = 4
C.heuristic = 2
D.heuristic = 0
E.heuristic = 0
F.heuristic = 0

# Define structure
# ( [child_nodes], cost_of_connection )
A.children = [([B, C], 1), ([D], 5)]
B.children = [([E], 2)]
C.children = [([F], 3)]

# Run AO*
print("Performing AO* Search...\n")
cost = ao_star(B)

print("\n----------------------------------")
print(f"Optimal cost from start node A: {cost}")
