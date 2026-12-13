class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        cols = len(grid[0])
        rows = len(grid)
        visited = set()
        res = 0
        def dfs(r,c):
            if r < 0 or r >= rows or c < 0 or c >= cols or (r,c) in visited or grid[r][c] != 1:
                return 0
            visited.add((r,c)) 

            return (1 + dfs(r,c+1)+
                    dfs(r,c-1)+
                    dfs(r+1,c)+
                    dfs(r-1,c))
            
        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1 and (row,col) not in visited:
                    count = 0
                    res = max(res,dfs(row,col))
        
        return res