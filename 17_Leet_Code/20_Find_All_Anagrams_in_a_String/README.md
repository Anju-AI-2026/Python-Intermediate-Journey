# 20 - Find All Anagrams in a String

**LeetCode Problem:** 438

**Difficulty:** Medium

**Topics:** Sliding Window, Array, String, Hash Table

## Problem

Given two strings `s` and `p`, return all the starting indices of `p`'s anagrams in `s`.

An anagram is a rearrangement of characters that contains the same characters with the same frequencies.

## Examples

**Example 1**

Input: `s = "cbaebabacd", p = "abc"`

Output: `[0, 6]`

**Example 2**

Input: `s = "abab", p = "ab"`

Output: `[0, 1, 2]`

## Approach: Sliding Window with Frequency Arrays

1. Create two frequency arrays of size 26.
2. Store the character frequencies of string `p`.
3. Maintain a sliding window of the same length as `p` in string `s`.
4. Add the current character to the window.
5. Remove the character that moves outside the window.
6. Compare both frequency arrays.
7. If the frequencies match, add the starting index to the result.

## Complexity Analysis

- **Time Complexity:** O(n) — Each character is processed once, and comparing two fixed-size arrays takes constant time.
- **Space Complexity:** O(1) — Two arrays of fixed size 26 are used.

Here, n is the length of string `s`.

## Concepts Practiced

- Sliding Window Technique
- Frequency Counting
- Arrays
- String Traversal
- Character Indexing
- Anagram Detection

## Learning Outcome

Learned how to identify anagrams efficiently using a fixed-size sliding window and character frequency arrays.