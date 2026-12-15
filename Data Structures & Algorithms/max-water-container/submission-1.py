class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        results = []

        while left < right:
            height = min(heights[left], heights[right])
            width = right - left

            water_volume = height * width
            results.append(water_volume)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
        
        return max(results)

        