class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)
        longest_sequence = 0

        for num in nums:
            if num - 1 not in nums:
                current_number = num
                current_sequence = 1

                while current_number + 1 in nums:
                    current_number += 1
                    current_sequence += 1
            
                longest_sequence = max(longest_sequence, current_sequence)
        
        return longest_sequence

            