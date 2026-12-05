class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 4:
            return n
        dp = [1,1]
        i = 2
        while i<=n:
            tmp = dp[0]
            dp[0] = dp[1] + dp[0]
            dp[1] = tmp
            i+=1
        return dp[0]
        
