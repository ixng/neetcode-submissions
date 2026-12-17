class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 0:
            return [[]]

        perms = self.permute(nums[1:]) 
        res = []
        for per in perms:
            for i in range(len(per) + 1): # put the num in num[0] in what ever places it can be in
                per_copy = per.copy()
                per_copy.insert(i,nums[0])
                res.append(per_copy)
        return res