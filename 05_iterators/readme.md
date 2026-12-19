# Python Iterators — Learning Module

A practical collection of Python programs exploring iterables, iterators, manual iteration, custom iterator classes, and sequential data processing.

This module progresses from understanding Python's built-in iterator mechanism to designing custom iterators and applying them to practical problems.

## Learning Roadmap

| File | Program | Main Learning Focus |
|---|---|---|
| `01_manual_iterator.py` | Manual Iterator Demonstration | `iter()`, `next()`, and `StopIteration` |
| `02_inventory_iterator.py` | Inventory Iterator | Processing structured data using iterators |
| `03_batch_processor.py` | Batch Processor | Sequential batch processing and `yield` |
| `04_iterable_vs_iterator.py` | Iterable vs Iterator | Understanding iterable and iterator differences |
| `05_custom_iterator_class.py` | Custom Iterator Class | Implementing `__iter__()` and `__next__()` |
| `06_custom_countdown_iterator.py` | Custom Countdown Iterator | Building a stateful countdown iterator |

## Concepts Covered

### 1. Iterator Fundamentals
- Understanding iterables and iterators.
- Creating iterators using `iter()`.
- Retrieving elements using `next()`.
- Understanding iterator exhaustion.
- Handling `StopIteration`.

### 2. Manual Iteration
- Iterating through sequences using `while` loops.
- Processing structured records.
- Tracking processed items.
- Applying conditions during iteration.

### 3. Custom Iterator Classes
- Creating classes that implement the iterator protocol.
- Understanding the purpose of `__iter__()`.
- Implementing `__next__()` to return successive values.
- Maintaining internal iterator state.
- Using `StopIteration` to signal completion.

### 4. Practical Iterator Applications
- Inventory stock monitoring.
- Processing student scores in batches.
- Creating custom number sequences.
- Implementing countdown behaviour.

### 5. Introduction to Generators
- Understanding `yield` through batch processing.
- Producing data incrementally.
- Exploring the relationship between generators and iterators.

## Repository Structure

```text
05_iterators/
│
├── 01_manual_iterator.py
├── 02_inventory_iterator.py
├── 03_batch_processor.py
├── 04_iterable_vs_iterator.py
├── 05_custom_iterator_class.py
├── 06_custom_countdown_iterator.py
│
└── README.md
```

## Running the Programs

Run any exercise from the repository root:

```bash
python 05_iterators/01_manual_iterator.py
```

To execute another exercise, replace the filename.

For example:

```bash
python 05_iterators/06_custom_countdown_iterator.py
```

## Learning Objectives

After completing this module, you should be able to:

- Differentiate between iterables and iterators.
- Create and consume iterators manually.
- Explain how iterator exhaustion works.
- Understand and implement the Python iterator protocol.
- Build custom iterator classes.
- Maintain state inside an iterator.
- Process data sequentially and in batches.
- Understand the foundational relationship between iterators and generators.

## Next Learning Direction

Further practice will explore iterator reusability, iterator utilities, and more advanced data-processing patterns.

The next dedicated learning module, **Generators**, will build upon these concepts.

---

**Learn how Python moves through data, one element at a time.**