class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        time = 0 
        fruits = 0
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fruits += 1
                if grid[r][c] == 2:
                    queue.append((r,c))
        
        moves = [[0,1],[0,-1],[1,0],[-1,0]]

        while queue and fruits > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr,dc in moves:
                    row,col = r + dr, c + dc
                    if (row in range(rows) and col in range(cols) and grid[row][col] == 1):
                        grid[row][col] = 2
                        queue.append((row,col))
                        fruits-=1
            time+=1
        
        return time if fruits == 0 else -1

                

        
          
                    
