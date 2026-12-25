class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        
        subset = []
        def dfs(mark):
            if mark >= len(nums): #base case if the index is out of bounds
                res.append(subset[:])
                return 
            
            subset.append(nums[mark])
            dfs(mark+1)
            subset.pop()
            dfs(mark+1)
            
        dfs(0)
        return res