def dfs_infinite(graph,start,goal):
    print(start,end="->") #print traversal

    if start==goal:
        print("Found goal!")
        return True
    
    #explore neighbors
    for neighbor in graph[start]:
        if dfs_infinite(graph,neighbor,goal):
            return True
        return False
    #Graph with cycle
graph={
    'A':['B'],
    'B':['C'],
    'C':['A'] #cycle back to A
}
print("DFS Traversal(infinite path problem):")
dfs_infinite(graph,'A','C')