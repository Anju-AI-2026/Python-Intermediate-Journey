# 16. 3Sum

**LeetCode Problem:** 15  
**Difficulty:** Medium  
**Topic:** Arrays, Sorting, Two Pointers

## Problem Description

Given an integer array `nums`, return all unique triplets `[nums[i], nums[j], nums[k]]` such that:

- The three indices are different.
- The sum of the three elements is zero.
- The result must not contain duplicate triplets.

## Examples

**Example 1**

Input: `[-1, 0, 1, 2, -1, -4]`

Output: `[[-1, -1, 2], [-1, 0, 1]]`

**Example 2**

Input: `[0, 1, 1]`

Output: `[]`

**Example 3**

Input: `[0, 0, 0]`

Output: `[[0, 0, 0]]`

## Approach

We use Sorting and the Two-Pointer Technique.

1. Sort the array.
2. Fix one element using a loop.
3. Use two pointers to find the remaining two elements.
4. If the sum is less than zero, move the left pointer forward.
5. If the sum is greater than zero, move the right pointer backward.
6. If the sum is zero, add the triplet to the result.
7. Skip duplicate values to avoid repeated triplets.

## Complexity Analysis

- **Time Complexity:** O(n²)
- **Extra Space Complexity:** O(1) auxiliary space, excluding sorting and the output array.

## Concepts Learned

- Array sorting
- Two-pointer technique
- Duplicate handling
- Nested iteration
- Efficient searching

## Files

- `solution.py` – Python solution
- `README.md` – Problem explanation and approach

## Run

```bash
python solution.py