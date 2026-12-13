class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0 #number of islands

        #dfs calc one island
        def dfs(row: int, col: int):
            if row < 0 or col < 0 or row >= len(grid) or col >= len(grid[row]) or grid[row][col] == "0":
                return

            grid[row][col] = "0"

            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == "1":
                    cnt += 1
                    dfs(i, j)

        return cnt
        
        #time complexity - O(m*n)
        #space complexity - O(1)
        #but input modified
            
