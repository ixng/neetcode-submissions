class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0
        seen = [False] * (amount + 1)
        q = deque([amount])
        count = 0
        while q:
            count+=1
            for _ in range(len(q)):
                curr = q.popleft()
                if not seen[curr]:
                    for coin in coins:
                        if curr - coin == 0:
                            return count 
                        elif curr - coin > 0:
                            q.append(curr - coin)
                seen[curr] = True        


        return -1