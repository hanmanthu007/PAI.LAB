

def water_jug_dfs(A, B, TARGET):
    visited = set()
    path = []

    def dfs(state):
        x, y = state

        if state in visited:
            return False

        visited.add(state)
        path.append(state)

        
        if x == TARGET or y == TARGET:
            return True

        
        next_states = [
            (A, y),                      
            (x, B),                      
            (0, y),             
            (x, 0),                      
            (x - min(x, B - y), y + min(x, B - y)),  
            (x + min(y, A - x), y - min(y, A - x))   
        ]

        for next_state in next_states:
            if dfs(next_state):
                return True

        path.pop()
        return False

    if dfs((0, 0)):
        print("\nSolution Found!")
        print("Path:")
        for step in path:
            print(step)
    else:
        print("\nNo solution possible.")



A = int(input("Enter capacity of Jug A: "))
B = int(input("Enter capacity of Jug B: "))
TARGET = int(input("Enter target amount: "))

water_jug_dfs(A, B, TARGET)
