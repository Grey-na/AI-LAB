#Breadth First Search (BFS) Algorithm in Python

from collections import deque


def bfs(graph,start,goal=None):
    visited=set()#to avoid revisiting nodes
    queue=deque([start]) #initialize a queue

    while queue:
        node = queue.popleft() #remove from front of queue

        if node not in visited:
            print(node,end="-> ")
            visited.add(node)

            #if goal found, stop
            if goal is not None and node==goal:
                print("Found goal!")
                return True
            
            #add unvisited neighbors to queue
            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

#Example usage
graph={
    'A':['B','C'],
    'B':['D','E'],
    'C':['F'],
    'D':[],
    'E':['F'],
    'F':[]
}
print("BFS Traversal:")
bfs(graph,'A','F')