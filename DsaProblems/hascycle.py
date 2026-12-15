def has_cycle(graph):
    state = {node : 0 for node in graph}
    
    def dfs(node):
        if state[node] == 1: return True
        if state[node] == 2: return False
        state[node] = 1
        
        for nei in graph[node]:
            if dfs(nei):
                return True
        state[node] = 2
        return False
    
    for node in graph:
        if dfs(node): return True
    return False

graph = {
"Python": ["FastAPI"],
"FastAPI": ["Full Stack"],
"Full Stack": ["Python"]
}
print("Circular prerequisite:", has_cycle(graph))