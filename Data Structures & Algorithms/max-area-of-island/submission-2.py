class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
        rows = len(grid)
        cols = len(grid[0])
        area = 0

        def dfs(x, y):
            grid[x][y] = -1
            area = 1
            dirs =[[0, 1], [1, 0], [0, -1], [-1, 0]]
            for dir in dirs:
                r = x + dir[0]
                c = y + dir[1]
                if 0 <= r < rows and  0 <= c < cols and grid[r][c] == 1:
                    area += dfs(r, c)
            return area
                    
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    area += dfs(i, j)
                    maxArea = max(area, maxArea)
                area = 0
        return maxArea

        