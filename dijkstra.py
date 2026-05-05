import heapq

def dijkstra(graph,start):
    distances={node: float('inf') for node in graph}
    distances[start]=0
    pq=[(0,start)]

    while pq:
        currDist,currNode = heapq.heappop(pq)
        
        for neighbour,weight in graph[currNode]:
            distance= currDist+weight
            if(distance<distances[neighbour]):
                distances[neighbour]=distance
                heapq.heappush(pq,(distance,neighbour))
    return distances
graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': []
}

result = dijkstra(graph, 'A')

print("Shortest distances from A:")
for node in result:
    print(node, ":", result[node])  