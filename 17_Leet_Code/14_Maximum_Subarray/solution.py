
class Solution:
    def maxSubArray(self, nums):
        current_sum = nums[0]
        maximum_sum = nums[0]

        for number in nums[1:]:
            current_sum = max(number, current_sum + number)
            maximum_sum = max(maximum_sum, current_sum)

        return maximum_sum


# Test cases
solution = Solution()

print(solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
print(solution.maxSubArray([1]))
print(solution.maxSubArray([5, 4, -1, 7, 8]))
