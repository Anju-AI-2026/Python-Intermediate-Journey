# 17. Container With Most Water

**LeetCode Problem:** 11  
**Difficulty:** Medium  
**Topic:** Arrays, Two Pointers, Greedy Algorithm

## Problem Description

You are given an integer array `height`, where each element represents the height of a vertical line.

Find two lines that, together with the x-axis, form a container that holds the maximum amount of water.

Return the maximum water area.

## Examples

**Example 1**

Input: `[1, 8, 6, 2, 5, 4, 8, 3, 7]`

Output: `49`

**Example 2**

Input: `[1, 1]`

Output: `1`

**Example 3**

Input: `[4, 3, 2, 1, 4]`

Output: `16`

## Approach

We use the Two-Pointer Technique.

1. Initialize two pointers at the beginning and end of the array.
2. Calculate the width between the pointers.
3. Find the smaller height between the two lines.
4. Calculate the current area using width × height.
5. Update the maximum area.
6. Move the pointer pointing to the shorter line.
7. Repeat until both pointers meet.

Moving the shorter line gives us a chance to find a taller boundary while reducing the width.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Extra Space Complexity:** O(1)

## Concepts Learned

- Two-pointer technique
- Greedy algorithm
- Area calculation
- Array traversal
- Time and space optimization

## Files

- `solution.py` – Python solution
- `README.md` – Problem explanation and approach

## Run

```bash
python solution.py