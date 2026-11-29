class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        q = deque()

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 0:
                    q.append((i,j))

        # print(q)

        while len(q) > 0:
            i,j = q.popleft()

            for ni,nj in [(i-1,j),(i+1,j),(i,j-1),(i,j+1)]:
                if(0<= ni <len(grid) and 0 <= nj< len(grid[0]) and
                grid[ni][nj] == 2147483647):
                    grid[ni][nj] = grid[i][j] + 1
                    q.append((ni,nj))

