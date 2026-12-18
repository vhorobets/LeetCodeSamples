class Solution:
    def findMaxFish(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        def dfs(row: int, col: int) -> int:
            if row < 0 or col < 0 or row >= rows or col >= cols or grid[row][col] == 0:
                return 0

            fish_count = grid[row][col]
            grid[row][col] = 0

            fish_count += dfs(row + 1, col)
            fish_count += dfs(row - 1, col)
            fish_count += dfs(row, col + 1)
            fish_count += dfs(row, col - 1)

            return fish_count

        current_max = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] != 0:
                    current_count = dfs(i, j)
                    if current_count > current_max:
                        current_max = current_count

        return current_max

        # Time Complexity: O(m * n)
        # Space Complexity: O(m * n) due to the recursion stack
        # The input grid is modified in-place