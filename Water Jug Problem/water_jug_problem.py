# Implememnt the water jug problem using python
from collections import deque

class Water_Jug_Problem:
    def __init__(self):
        maxA = int(input("Enter the capacity of jug A : "))
        maxB = int(input("Enter the capacity of jug B : "))
        self.capacity_jug = (maxA, maxB)
        print(f"-------------------------------------")
        
        finalA = int(input("Enter the final state of A you want : "))
        finalB = int(input("Enter the final state of B you want : "))
        self.final_jug = (finalA, finalB)
        print(f"-------------------------------------")
        
        currA = int(input("Enter the initail state of A you want : "))
        currB = int(input("Enter the initail state of B you want : "))
        self.initial_jug = (currA, currB)
        print(f"-------------------------------------")
        
        print(f"Inital jug : {self.initial_jug}")
        print(f"Final jug : {self.final_jug}")
        print(f"-------------------------------------")
        
        self.visited = set()
        self.steps = []
    
    def solution_dfs(self):
        maxA, maxB = self.capacity_jug
        curr_jug = self.initial_jug
        
        stack = [(curr_jug, [curr_jug])]
        self.visited.add(curr_jug)
        
        while(len(stack) > 0):
            # self.steps.append(stack.top())
            curr_jug, path = stack.pop()
            
            if curr_jug == self.final_jug:
                self.steps = path
                return
            
            currA, currB = curr_jug
            next_stage = [
                (maxA, currB),
                (currA, maxB),
                (0, currB),
                (currA, 0),
                (currA - min(currA, maxB - currB), currB + min(currA, maxB - currB)),  # Pour A -> B
                (currA + min(currB, maxA - currA), currB - min(currB, maxA - currA))   # Pour B -> A
            ]
            
            for stage in next_stage:
                if stage not in self.visited:
                    self.visited.add(stage)
                    stack.append((stage, path + [stage]))
                    
    def solution_bfs(self):
        maxA, maxB = self.capacity_jug
        curr_jug = self.initial_jug
        
        queue = deque([(curr_jug, [curr_jug])])
        self.visited.add(curr_jug)
        
        while(len(queue) > 0):
            curr_jug, path = queue.popleft()
            
            if curr_jug == self.final_jug:
                self.steps = path
                return
            
            currA, currB = curr_jug
            next_stage = [
                (maxA, currB),
                (currA, maxB),
                (0, currB),
                (currA, 0),
                (currA - min(currA, maxB - currB), currB + min(currA, maxB - currB)),
                (currA + min(currB, maxA - currA), currB - min(currB, maxA - currA)),
            ]
            
            for stage in next_stage:
                if stage not in self.visited:
                    self.visited.add(stage)
                    queue.append((stage, path + [stage]))
            
    
    def answer(self):
        self.solution_bfs()
        
        if self.steps:
            print(f"There is the solution to achive {self.final_jug} from {self.initial_jug} when the capadcity is {self.capacity_jug}\n")
            for i, step in enumerate(self.steps):
                print(f"Step {i}: {step}")
        else:
            print(f"There is no solution to achive {self.final_jug} from {self.initial_jug} when the capadcity is {self.capacity_jug}")
            
            
wjp = Water_Jug_Problem()

wjp.answer()   