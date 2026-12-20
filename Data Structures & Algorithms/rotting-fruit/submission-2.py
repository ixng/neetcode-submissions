class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh,mins = 0, 0
        rows,cols = len(grid), len(grid[0])
        rotten = deque()
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == 1:
                    fresh+=1
                if grid[row][col] == 2:
                    rotten.append((row,col))
        
        moves = [[0,1],[0,-1],[1,0],[-1,0]] # right,left,down,up
        while rotten and fresh > 0:
            for _ in range(len(rotten)):
                row,col = rotten.popleft()
                for rd,cd in moves:
                    r = row + rd
                    c = col + cd
                    if r in range(rows) and c in range(cols) and grid[r][c] == 1:
                        rotten.append((r,c))
                        fresh -= 1
                        grid[r][c] = 2
            mins += 1
        
        return mins if fresh == 0 else -1
                    



