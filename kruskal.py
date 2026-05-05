def find(parent , node):
    if(parent[node]!=node):
        parent[node]= find(parent,parent[node])
    return parent[node]

def union(parent,rank,u,v):
    root_u=find(parent,u)
    root_v=find(parent,v)
    
    if(root_u!=root_v):
        if(rank[root_v]>rank[root_u]):
            parent[root_u]=root_v
        elif rank[root_u]>rank[root_v]:
            parent[root_v]=root_u
        else:
            parent[root_v]=root_u
            rank[root_u]+=1

def kruskal(graph):
    edges=[]
    
    for u in graph:
        for v,w in graph[u]:
            edges.append((w,u,v))
    
    edges.sort()
    
    parent={}
    rank={}
    
    for node in graph:
        parent[node]=node
        rank[node]=0
    
    mst=[]
    total_cost=0
    for w,u,v in edges:
        if find(parent,u)!=find(parent,v):
            union(parent,rank,u,v)
            total_cost+=w
            mst.append((u,v,w))
    
    print("Edges in MST: ")
    
    for u,v,w in mst:
        print(f"{u}->{v}: {w}")
    
    print("Total cost: ",total_cost)
            
    
 
 
    
graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('A', 2), ('C', 1), ('D', 4)],
    'C': [('A', 3), ('B', 1), ('D', 5)],
    'D': [('B', 4), ('C', 5)]
}

kruskal(graph)
    
    