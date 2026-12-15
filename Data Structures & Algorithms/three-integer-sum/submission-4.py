class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()

        for i in range(len(nums)):
            left_pointer = i + 1
            right_pointer = len(nums) - 1

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            while left_pointer < right_pointer:
                total_sum = nums[i] + nums[left_pointer] + nums[right_pointer]

                if total_sum > 0:
                    right_pointer -= 1
                elif total_sum < 0:
                    left_pointer += 1
                else:
                    triplets.append([nums[i], nums[left_pointer], nums[right_pointer]])
                    right_pointer -= 1
                    left_pointer += 1

                    while left_pointer < right_pointer and nums[left_pointer] == nums[left_pointer - 1]:
                        left_pointer += 1

                    while left_pointer < right_pointer and nums[right_pointer] == nums[right_pointer + 1]:
                        right_pointer -= 1
            
        return triplets
            
        