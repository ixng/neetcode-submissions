class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = ""
        resLen = 0

        def expand(l,r):
            while l>=0 and r < len(s) and s[l] == s[r]:
                nonlocal res
                if len(res) < (r - l + 1):
                    res = s[l:r+1]
                    resLen = len(res)
                l-=1
                r+=1
        for i in range(len(s)):
            #odd expansion
            l,r = i,i
            expand(i,i)
            
            #even expansion
            expand(i,i+1)
        
        return res
        