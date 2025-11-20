from collections import deque

def notvisited_BFS(G, vs):
    """
        BFS starting innodes from vs.
        In directed graph finds nodes not pointed by any edge.
    """
    visited = set()
    queue = deque()
    for v in vs:
        queue.append(v)
    while queue:
        y = queue.popleft()
        for w in G[y]:
            if w not in visited:
                visited.add(w)
                queue.append(w)
    return vs - visited

def simplify_BFS(G, v):
    """
        Returns nodes visited only once (without starting node).
    """
    visited = set()
    visited_twice = set()
    queue = deque()
    queue.append(v)
    visited.add(v)
    while queue:
        y = queue.popleft()
        for w in G[y]:
            if w not in visited:
                visited.add(w)
                queue.append(w)
            else:
                visited_twice.add(w)
    
    return visited - visited_twice - {v}

def simplify_graph(G):
    """
        Returns "simplified" graph without edges pointing to nodes
        that are accesable by BFS by other path.
    """
    n = len(G)
    new_G = [[] for _ in range(n)]
    for v in range(n):
        new_G[v] = simplify_BFS(G, v)
    
    return new_G

def calculate_FNF(G, w):
    """
        Calculates Foaty Normal Form.
    """
    FNF = []
    vs = set(range(len(G)))

    # In loop we calculate which nodes are not accesable from other with BFS
    # After every iteration these nodes are no longer starting points of BFS
    # In directed graphs same effect as deleting them from the graph
    while len(vs)>0:
        FNF.append(notvisited_BFS(G, vs))
        vs = vs - FNF[-1]
    
    return [[ w[num] for num in nums] for nums in FNF]

def calculate_solution(equasions: dict[dict[set]], w: str, print_results = True):
    # There are 2 loops effectively as val and val2 have one element
    D = {(key, key2) for key, val in equasions.items() for key2, val2 in equasions.items() for y, ys in val.items() for x, xs in val2.items() if y in xs or x in ys or x == y}
    
    if print_results: 
        print(f"RESULTS:\n")
        print(f"D = {sorted(list(D))}")
        print()
    
    I = {(key, key2) for key in equasions.keys() for key2 in equasions.keys() if (key, key2) not in D}
    
    if print_results:
        print(f"I = {sorted(list(I))}")
        print()

    G = [set() for _ in range(len(w))]

    for i, a in enumerate(w):
        for j, b in enumerate(w[i+1:]):
            if (a,b) in D:
                G[i].add(i+j+1)
    
    G = simplify_graph(G)

    FNF = calculate_FNF(G, w)

    if print_results: 
        print(f"FNF = {FNF}")

    return D, I, FNF, G