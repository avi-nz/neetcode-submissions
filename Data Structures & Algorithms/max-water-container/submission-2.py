class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        max_water_volume = 0

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left

            water_volume = height * width
            max_water_volume = max(max_water_volume, water_volume)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return max_water_volume

        