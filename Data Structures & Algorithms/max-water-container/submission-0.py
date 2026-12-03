class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_h = 0
        max_w = 0
        max_area = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            left = heights[l]
            right = heights[r]
            h = min(left,right)
            area = (r - l) * h
            max_area = max(max_area, area)
            if left < right:
                l+=1
            else:
                r-=1
        
        return max_area
            