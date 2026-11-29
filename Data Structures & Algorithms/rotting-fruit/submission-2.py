class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = deque()
        one_count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append((i,j))
                elif grid[i][j] == 1:
                    one_count += 1
        time = 0
        while q and one_count>0:
            for k in range(len(q)):
                i,j = q.popleft()


                for n_i, n_j in [[i-1,j], [i+1,j],[i,j-1],[i,j+1]]:
                    if (0 <= n_i < len(grid) and
                    0 <= n_j < len(grid[0]) and grid[n_i][n_j] == 1):

                        grid[n_i][n_j] = 2
                        q.append((n_i, n_j))
                        one_count -= 1
            time+=1

        return -1 if one_count != 0 else time
