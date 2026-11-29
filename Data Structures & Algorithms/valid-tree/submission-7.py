class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        #need to create hm first
        #dfs to map all nodes to neighbors
        #later check... should only connect to other nodes that are not already in cycle/graph

        #each of them should only be second part of edge in one way\

        if len(edges) == 0 or len(edges) == 1:
            return True
        
        adj = {i: [] for i in range(n)}

        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        visited = set()

        
        def dfs(i,prev):
            if i in visited:
                return False
            
            # if i is None:
            #     return True
            
            visited.add(i)

            for j in adj[i]:
                if j == prev:
                    continue
                if not dfs(j,i):
                    return False

            return True
        
        return dfs(0,-1) and n == len(visited)
                



        