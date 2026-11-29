class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        root_hm = {}
        adj_list = {}

        for node, nei in edges:
            if node not in adj_list:
                adj_list[node] = []
            if nei not in adj_list:
                adj_list[nei] = []
            adj_list[node].append(nei)
            adj_list[nei].append(node)

        visited = set()
        def dfs(node, root):
            if node in visited:
                return
            root_hm[node] = root
            visited.add(node)
            if node in adj_list:
                for nei in adj_list[node]:
                    dfs(nei, root)
            # return

        for node in range(n):
            if node not in visited:
                dfs(node, node)
        

        unique = set()

        for node, root in root_hm.items():
            if root not in unique:
                unique.add(root)
        
        return len(unique)

            

        