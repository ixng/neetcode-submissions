class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        self.backtrack([],[False] * len(nums), nums) # perm holds curr permu, pick hold the information whether a number is alr used in the perm or not
        return self.res
    
    def backtrack(self, perm: List[int], pick: List[bool], nums: List[int]):
        if len(nums) == len(perm):
            self.res.append(perm.copy())
            return
        
        for i in range(len(nums)):
            if not pick[i]:
                perm.append(nums[i])
                pick[i] = True
                self.backtrack(perm,pick,nums)
                perm.pop()
                pick[i] = False
        