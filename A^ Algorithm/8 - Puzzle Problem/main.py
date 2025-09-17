def printMat(mat):
    for row in mat:
        print(f"      {row}")
    print()
    
# Finding h(n)
def heuristic(state, goal):
    dist = 0
    for i in range(3):  
        for j in range(3):
            val = state[i][j]
            if val != 0:
                for x in range(3):
                    for y in range(3):
                        if goal[x][y] == val:
                            dist += abs(i - x) + abs(j - y)
                            
    return dist

# Finding  the blank space
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i,j

# Generation of next steps
def neighbors(state):
    x, y = find_blank(state)
    moves = []
    directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]
    
    for dx, dy in directions:
        nx, ny = x+dx, y+dy
        
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            moves.append(new_state)
            
    return moves

# Actual algorithm

def a_star(start, goal):
            #(f,                      g, state, path)
    queue = [(heuristic(start, goal), 0, start, [])]
    visited = set()
    
    while len(queue) > 0:
        # take state with lowest f
        queue.sort(key=lambda x: x[0])  
        f, g, state, path = queue.pop(0)
        
        if state == goal:
            return path + [state]
        
        visited.add(str(state))
        
        for nxt in neighbors(state):
            if str(nxt) not in visited:
                g_new = g + 1
                f_new = g_new + heuristic(nxt, goal)
                queue.append((f_new, g_new, nxt, path + [state]))
                
    return None
        
        


finalMat = [[0 for _ in range(3)] for _ in range(3)]
initialMat = [[0 for _ in range(3)] for _ in range(3)]
print("**NOTE : -1 signifies the empty space in the puzzle**")

print(f"Enter Final/Goal Matrix : \n")
for i in range(3):
    for j in range(3):
        finalMat[i][j] = int(input(f"Enter [{i}, {j}] : "))
        
print(f"Enter Initial Matrix : \n")
for i in range(3):
    for j in range(3):
        initialMat[i][j] = int(input(f"Enter [{i}, {j}] : "))
        
print(f"-----------------------------------------")

solution = a_star(finalMat, initialMat)

if solution:
    print(f"Solution is found in, {len(solution) - 1} moves : ")
    for i, step in enumerate(solution):
        print(f"Step {i} : ")
        printMat(step)
        
else:
    print("No solution is found")
