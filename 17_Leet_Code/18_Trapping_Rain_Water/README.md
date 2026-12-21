# 18. Trapping Rain Water

**LeetCode Problem:** 42  
**Difficulty:** Hard  
**Topic:** Arrays, Two Pointers

## Problem Description

Given an array `height` representing the elevation map where each element represents the height of a bar, calculate how much rainwater can be trapped between the bars.

## Examples

**Example 1**

Input: `[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]`

Output: `6`

**Example 2**

Input: `[4, 2, 0, 3, 2, 5]`

Output: `9`

**Example 3**

Input: `[3, 0, 2, 0, 4]`

Output: `7`

## Approach

We use the Two-Pointer Technique.

1. Initialize left and right pointers.
2. Maintain `left_max` and `right_max` to track maximum heights.
3. Compare the heights at both pointers.
4. Process the side with the smaller height.
5. Calculate trapped water using the difference between the maximum height and current height.
6. Move the corresponding pointer.
7. Continue until both pointers meet.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Extra Space Complexity:** O(1)

## Concepts Learned

- Two-pointer technique
- Tracking maximum values
- Water accumulation
- Array traversal
- Space optimization

## Files

- `solution.py` – Python solution
- `README.md` – Problem explanation and approach

## Run

```bash
python solution.py