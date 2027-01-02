class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        if len(p) > len(s):
            return []

        # Store character frequencies of p and the current window
        p_count = [0] * 26
        window_count = [0] * 26

        for char in p:
            p_count[ord(char) - ord('a')] += 1

        result = []
        window_size = len(p)

        for right in range(len(s)):

            # Add the current character to the window
            window_count[ord(s[right]) - ord('a')] += 1

            # Remove the character outside the sliding window
            if right >= window_size:
                left = right - window_size
                window_count[ord(s[left]) - ord('a')] -= 1

            # Matching frequencies mean an anagram is found
            if window_count == p_count:
                result.append(right - window_size + 1)

        return result


# Test cases
if __name__ == "__main__":
    sol = Solution()

    print(sol.findAnagrams("cbaebabacd", "abc"))  # [0, 6]
    print(sol.findAnagrams("abab", "ab"))         # [0, 1, 2]
    print(sol.findAnagrams("baa", "aa"))          # [1]
    print(sol.findAnagrams("hello", "xyz"))       # []