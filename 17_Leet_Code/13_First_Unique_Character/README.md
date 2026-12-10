# First Unique Character in a String

**LeetCode Problem:** [#387 - First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/)

**Difficulty:** Easy

**Topics:** String, Hash Table

## Problem Description

Given a string `s`, find the first non-repeating character in it and return its index.

If it does not exist, return `-1`.

## Approach

Use a dictionary to count the frequency of each character.

1. Create an empty dictionary.
2. Traverse the string and count how many times each character appears.
3. Traverse the string again using `enumerate()`.
4. Return the index of the first character whose frequency is 1.
5. If no unique character exists, return `-1`.

## Python Concepts Used

- Dictionary
- String traversal
- `get()`
- `enumerate()`
- Conditional statements
- Loops

## Complexity Analysis

- **Time Complexity:** O(n) — The string is traversed twice.
- **Space Complexity:** O(1) — The dictionary stores character frequencies. The character set is limited to lowercase English letters in the problem constraints.

## Examples

| Input | Output |
|---|---|
| `"leetcode"` | `0` |
| `"loveleetcode"` | `2` |
| `"aabb"` | `-1` |

## Learning Outcome

Learned how to count character frequencies using a dictionary and find the first non-repeating character efficiently.