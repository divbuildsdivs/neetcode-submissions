class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        q = deque()
        time = 0
        fresh = 0

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    q.append((i, j))
        dirs = [[0, 1], [1, 0], [0, -1], [-1, 0]]
        while len(q) > 0 and fresh > 0:
            for i in range(len(q)):
                r, c = q.popleft()
                
                for dir in dirs:
                    x = r + dir[0]
                    y = c + dir[1]

                    if 0 <= x < rows and  0 <= y < cols and grid[x][y] == 1:
                        fresh -= 1
                        grid[x][y] = 2
                        q.append((x, y))
            time += 1

        return time if fresh == 0 else -1

        
            

        