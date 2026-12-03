class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for i in range(0,len(nums)-1):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            j = i + 1
            k = len(nums) - 1
            while j < k:
                three_sum = nums[i] + nums[j] + nums[k]
                if three_sum < 0:
                    j+=1
                elif three_sum > 0:
                    k-= 1
                else:
                    res.append([nums[i],nums[j],nums[k]])
                    j+=1
                    while j < k and nums[j] == nums[j-1]: # checks if the same thing has been added before
                        j+=1
        return res
        