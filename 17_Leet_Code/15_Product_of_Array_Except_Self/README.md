# 15. Product of Array Except Self

**LeetCode Problem:** 238  
**Difficulty:** Medium  
**Topic:** Arrays, Prefix and Suffix Products

## Problem Description

Given an integer array `nums`, return an array where each element contains the product of all elements except the element at that index.

The solution must not use division and should run in O(n) time.

## Examples

**Example 1**

Input: `[1, 2, 3, 4]`

Output: `[24, 12, 8, 6]`

**Example 2**

Input: `[-1, 1, 0, -3, 3]`

Output: `[0, 0, 9, 0, 0]`

## Approach

We use Prefix and Suffix Products.

1. Initialize a result array with 1s.
2. Traverse from left to right and calculate prefix products.
3. Traverse from right to left and calculate suffix products.
4. Multiply both products to get the final answer.

## Complexity Analysis

- **Time Complexity:** O(n)
- **Extra Space Complexity:** O(1), excluding the output array.

## Concepts Learned

- Prefix products
- Suffix products
- Array traversal
- Space optimization
- Handling zero values

## Files

- `solution.py` – Python solution
- `README.md` – Problem explanation and approach

## Run

```bash
python solution.py