class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        streaks = []
        consecutive_ones = 0
        previous_was_one = False

        for num in nums:
            if previous_was_one and num == 1:
                consecutive_ones += 1
            elif num == 1:
                previous_was_one = True
                consecutive_ones += 1
            else:
                streaks.append(consecutive_ones)
                previous_was_one = False
                consecutive_ones = 0
        
        streaks.append(consecutive_ones)
        
        return max(streaks)