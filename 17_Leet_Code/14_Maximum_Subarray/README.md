# 14. Maximum Subarray

**LeetCode Problem:** [53. Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)

**Difficulty:** Medium

**Topics:** Array, Dynamic Programming, Kadane's Algorithm

## Problem Statement

Given an integer array `nums`, find the contiguous subarray (containing at least one number) that has the largest sum and return its sum.

## Examples

**Example 1**

```python
Input: nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6
```

Explanation: The subarray `[4, -1, 2, 1]` has the largest sum of `6`.

**Example 2**

```python
Input: nums = [1]
Output: 1
```

**Example 3**

```python
Input: nums = [5, 4, -1, 7, 8]
Output: 23
```

## Approach: Kadane's Algorithm

Kadane's Algorithm efficiently finds the maximum sum of a contiguous subarray.

The algorithm maintains two variables:

- `current_sum`: Maximum subarray sum ending at the current position.
- `maximum_sum`: Largest subarray sum found so far.

For every element, decide whether to:

1. Start a new subarray from the current element.
2. Extend the previous subarray by adding the current element.

Update the maximum sum whenever a larger value is found.

## Python Solution

Refer to `solution.py` for the implementation using Kadane's Algorithm.

## Complexity Analysis

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n) | Each array element is visited once. |
| Space | O(1) | Only two variables are used for tracking sums. |

## Key Learnings

- Understanding contiguous subarrays.
- Applying Dynamic Programming concepts.
- Learning Kadane's Algorithm.
- Making optimal decisions while traversing an array.
- Handling arrays containing negative numbers.
- Improving an approach to achieve linear time complexity.

## Folder Structure

```text
14_Maximum_Subarray/
├── solution.py
└── README.md
```

**Learning takeaway:** A maximum subarray can be found efficiently by deciding at each position whether to extend the existing subarray or start a new one.