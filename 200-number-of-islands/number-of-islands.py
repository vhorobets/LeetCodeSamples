class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        cnt = 0 #number of islands
        rows, cols = len(grid), len(grid[0])

        #dfs calc one island
        def dfs(row: int, col: int):
            if row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] == "0":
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
        
        # Time Complexity: O(m * n)
        # Space Complexity: O(m * n) due to the recursion stack
        # No additional visited set is required
        # The input grid is modified in-place
            
