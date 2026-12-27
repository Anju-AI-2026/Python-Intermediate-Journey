class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        left = 0
        longest = 0

        for right in range(len(s)):

            # Remove characters until the duplicate is eliminated
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])

            # Update the longest window length
            longest = max(longest, right - left + 1)

        return longest

# Test cases
if __name__ == "__main__":
    sol = Solution()

    print(sol.lengthOfLongestSubstring("abcabcbb"))  # 3
    print(sol.lengthOfLongestSubstring("bbbbb"))     # 1
    print(sol.lengthOfLongestSubstring("pwwkew"))    # 3
    print(sol.lengthOfLongestSubstring(""))          # 0
    print(sol.lengthOfLongestSubstring("abcdef"))    # 6