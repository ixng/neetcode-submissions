class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        self.backtrack([], nums, [False] * len(nums))
        return self.res

    
    def backtrack(self, perms: List[int], nums: List[int], pick: List[bool]):
        if len(perms) == len(nums):
            self.res.append(perms[:])
            return 
        
        for i in range(len(nums)):
            if not pick[i]:
                pick[i] = True
                perms.append(nums[i])
                self.backtrack(perms,nums,pick)
                perms.pop()
                pick[i] = False

