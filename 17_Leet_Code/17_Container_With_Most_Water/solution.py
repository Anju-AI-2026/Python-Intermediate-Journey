class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1

        maximum_area = 0

        while left < right:
            width = right - left
            current_height = min(height[left], height[right])

            area = width * current_height

            maximum_area = max(maximum_area, area)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return maximum_area


# Test cases
solution = Solution()

print(solution.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
print(solution.maxArea([1, 1]))
print(solution.maxArea([4, 3, 2, 1, 4]))