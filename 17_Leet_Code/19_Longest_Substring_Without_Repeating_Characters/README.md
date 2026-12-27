# 19 - Longest Substring Without Repeating Characters

**LeetCode Problem:** 3

**Difficulty:** Medium

**Topics:** Sliding Window, Two Pointers, Hash Set

## Problem

Given a string `s`, find the length of the longest substring without repeating characters.

## Examples

**Example 1**

Input: `s = "abcabcbb"`

Output: `3`

**Example 2**

Input: `s = "bbbbb"`

Output: `1`

**Example 3**

Input: `s = "pwwkew"`

Output: `3`

## Approach: Sliding Window with Set

1. Create a set to store unique characters in the current window.
2. Use two pointers, `left` and `right`, to maintain the window.
3. Expand the window by moving the right pointer.
4. If a duplicate character appears, remove characters from the left until the duplicate is eliminated.
5. Update the maximum window length.
6. Return the longest substring length.

## Complexity Analysis

- **Time Complexity:** O(n) — Each character is added and removed at most once.
- **Space Complexity:** O(min(n, k)) — The set stores unique characters in the current window.

Here, n is the string length and k is the character-set size.

## Concepts Practiced

- Sliding Window Technique
- Two Pointers
- Sets
- String Traversal
- Duplicate Detection
- Maximum Value Tracking

## Learning Outcome

Learned how to find the longest substring without repeating characters efficiently using a sliding window and a set.