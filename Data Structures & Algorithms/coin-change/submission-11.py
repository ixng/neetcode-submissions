class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #[1,5,10]
        cache = {}
        def dfs(total):
            if total == 0:
                return 0

            if total in cache:
                return cache[total]
            res = amount + 1
            for coin in coins:
                if total - coin >= 0:
                    res = min(res, 1 + dfs(total - coin))
            cache[total] = res
            return res
        
        ans = dfs(amount)
        return ans if ans != amount + 1 else -1
        

            