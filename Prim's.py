import heapq

def prims(graph,start):
    visited=set()
    min_heap=[(0,start)]
    total_cost=0
    
    while min_heap:
        cost,node= heapq.heappop(min_heap)
        if node not in visited:
            visited.add(node)
            total_cost+=cost
            print(f"Visited: {node}, Cost: {cost}")
            
            for neighbor, weight in graph[node]:
                if neighbor not in visited:
                    heapq.heappush(min_heap,(weight,neighbor))
    print("Total cost", total_cost)
    

graph={
    'A': [('B',1),('C',3)],
    'B': [('A',1),('C',2),('D',4)],
    'C': [('A',3),('B',2),('D',1)],
    'D':[('B',4),('C',1)]
}
prims(graph,'A')