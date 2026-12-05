class Solution:
    def climbStairs(self, n: int) -> int:
        one,two = 1,1
        i = 2
        while i<=n:
            tmp = one
            one = two + one
            two = tmp
            i+=1
        return one
        
