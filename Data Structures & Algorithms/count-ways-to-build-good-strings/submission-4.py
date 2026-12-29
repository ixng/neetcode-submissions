class Solution:
    def countGoodStrings(self, low: int, high: int, zero: int, one: int) -> int: 
        def dfs(length,cache):
            
            if length > high:
                return 0
            if length in cache:
                return cache[length]

            if length >= low:
                cache[length] = 1
            else:
                cache[length] = 0
            
            cache[length] += (dfs(length+zero,cache) + dfs(length+one,cache))

            return cache[length]
            

        dfs(0,{})
        return dfs(0,{}) % 1000000007

        