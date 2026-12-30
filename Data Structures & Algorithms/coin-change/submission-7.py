class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if not amount:
            return 0 

        queue = deque([amount])
        res = 0
        seen = [False] * (amount+1)
        while queue:
            res += 1
            for _ in range(len(queue)):
                curr = queue.popleft()
                if not seen[curr]:
                    for coin in coins:
                        total = curr - coin
                        if total == 0:
                            return res
                        elif total > 0:
                            queue.append(total)
                        else:
                            continue
                seen[curr] = True 
        
        return -1 