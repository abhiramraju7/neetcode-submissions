class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        par = [i for i in range(len(edges) + 1)]
        rank = [1] * (len(edges) + 1)

        def find(n):
            p = par[n]

            while(p != par[p]):
                par[p] = par[par[p]]
                p = par[p]
            
            return p
        
        def union(n1,n2):
            p1,p2 = find(n1), find(n2)

            if p1 == p2:
                return False
            
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]

            else:
                par[p1] = p2
                rank[p2] += rank[p1]
            
            return True

        
        for n1,n2 in edges:
            if not union(n1,n2):
                return [n1,n2]
        












        # visited = set()
        # adj_list = {}

        # for node,nei in edges:
        #     if node not in adj_list:
        #         adj_list[node] = []
            
        #     if nei not in adj_list:
        #         adj_list[nei] = []
            
        #     adj_list[node].append(nei)
        #     adj_list[nei].append(node)






        