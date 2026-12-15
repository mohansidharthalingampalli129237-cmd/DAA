class Solution:
    def maxSubarraySumCircular(self, nums):
        total = sum(nums)

        current_max = best_max = nums[0]
        current_min = best_min = nums[0]

        for num in nums[1:]:
            current_max = max(num, current_max + num)
            best_max = max(best_max, current_max)

            current_min = min(num, current_min + num)
            best_min = min(best_min, current_min)

        # If all numbers are negative
        if best_max < 0:
            return best_max

        # Maximum circular sum
        circular_max = total - best_min

        return max(best_max, circular_max)