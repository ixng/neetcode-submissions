class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int: 
            
        dp = {0: 1} #length -> strs with that length
            

        for i in range(1,high + 1):
            dp[i] = (dp.get(i-zero,0) + dp.get(i-one,0)) % 1000000007

        return sum([dp[i] for i in range(low,high+1)]) % 1000000007

        