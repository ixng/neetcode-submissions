class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        queue = deque()
        queue.append(amount)
        seen = [False] * (amount + 1)
        res = 0
        while queue:
            res +=1
            for _ in range(len(queue)):
                curr = queue.popleft()
                if not seen[curr]:
                    for num in coins:
                        if curr - num > 0:
                            queue.append((curr-num))
                        if curr - num == 0:
                            return res
                        if curr - num < 0:
                            continue
                    
                    seen[curr] = True 
        return -1



        
            