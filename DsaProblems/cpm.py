# Course Prerequisite Management
# Model dependencies as a directed graph and find a valid learning order.
# Problem statement
# A student must finish all prerequisite courses before starting advanced courses. Use a graph to
# represent dependencies, find a valid course order, and identify any circular prerequisites.
# Python SQL
# FastAPI React
# Full Stack
# Each arrow means the source course must be completed before the destination course. Python and
# SQL are both prerequisites for FastAPI; FastAPI and React are prerequisites for Full Stack.

from collections import deque

def bfs(graph):
    indeg = {node : 0 for node in graph}
    for node in graph:
        for nei in graph[node]:
            indeg[nei] += 1
            
    que = deque()
    for node in indeg:
        if indeg[node] == 0:
            que.append(node)
            
    order = []
    while que:
        node = que.popleft()
        order.append(node)
        
        for nei in graph[node]:
            indeg[nei] -= 1
            if indeg[nei] == 0:
                que.append(nei)
                           
    if len(order) != len(graph):
        return "Circular dependency detected"
    return order

graph = {
"Python": ["FastAPI"],
"SQL": ["FastAPI"],
"FastAPI": ["Full Stack"],
"React": ["Full Stack"],
"Full Stack": []
}

print(bfs(graph))