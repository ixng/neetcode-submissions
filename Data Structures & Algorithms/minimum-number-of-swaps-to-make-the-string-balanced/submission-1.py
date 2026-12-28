class Solution:
    def minSwaps(self, s: str) -> int:
        extra_closes = 0
        max_closes = 0
        for ch in s:
            if ch == "]":
                extra_closes +=1 
            else:
                max_closes = max(max_closes,extra_closes)
                extra_closes -=1
        
        return (max_closes + 1) // 2