# Valid Parentheses

**LeetCode Problem:** [#20 - Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)

**Difficulty:** Easy

**Topics:** Stack, String

## Problem Description

Given a string `s` containing only the characters `(`, `)`, `{`, `}`, `[` and `]`, determine if the input string is valid.

A string is valid if:
- Every opening bracket has the correct matching closing bracket.
- Brackets are closed in the correct order.
- Every closing bracket has a corresponding opening bracket.

## Approach

Use a **Stack** to keep track of opening brackets.

1. Create an empty stack.
2. Store the matching opening brackets in a dictionary.
3. Traverse each character in the string.
4. If the character is an opening bracket, push it onto the stack.
5. If it is a closing bracket, check whether the stack is empty or the top opening bracket does not match. If either condition is true, return `False`.
6. After traversing the string, return `True` only if the stack is empty.

## Python Concepts Used

- Stack
- Dictionary
- `append()`
- `pop()`
- Conditional statements
- Loops

## Complexity Analysis

- **Time Complexity:** O(n) — Each character is processed once.
- **Space Complexity:** O(n) — The stack may store up to n opening brackets.

## Examples

| Input | Output |
|---|---|
| `"()"` | `True` |
| `"()[]{}"` | `True` |
| `"(]"` | `False` |
| `"([)]"` | `False` |
| `"{[]}"` | `True` |

## Learning Outcome

Learned how to use a stack to validate matching brackets and understand the LIFO principle.