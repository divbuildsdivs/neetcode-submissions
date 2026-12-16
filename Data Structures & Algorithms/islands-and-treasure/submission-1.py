class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        visited = set()
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 0:
                    queue.append((i,j))
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        while queue:
            for i in range(len(queue)):
                x, y = queue.popleft()
                for dir in dirs:
                    xn = x + dir[0]
                    yn = y + dir[1]
                    if 0 <= xn < rows and 0 <= yn < cols and grid[xn][yn] == 2147483647:
                        grid[xn][yn] = grid[x][y] + 1
                        queue.append((xn, yn))
            


