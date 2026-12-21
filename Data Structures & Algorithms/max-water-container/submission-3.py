class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left , right = 0 , len(heights) -1 
        water_area = 0 
        while left < right:
            height = (min(heights[left] , heights[right])) 
            width = right - left
            area = height * width 
            water_area = max(area , water_area)
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        return water_area