# LeetCode Python Solutions

This repository contains a collection of LeetCode problems and utility functions implemented in Python. Each problem is organized into separate files with multiple solution approaches where applicable.

## Repository Structure

### LeetCode Problems (18 files)

| File | Problem Description | Implementations |
|------|-------------------|----------------|
| `add_one.py` | Plus One - Increment large integer represented as array | 4 |
| `factorial.py` | Calculate factorial of a number | 2 |
| `fibonacci.py` | Generate Fibonacci sequence | 3 |
| `group_anagrams.py` | Group anagrams together | 1 |
| `intersection.py` | Find intersection of two arrays | 2 |
| `isPalindrome.py` | Check if integer is palindrome | 2 |
| `isstrpalindrome.py` | Check if string is palindrome | 2 |
| `isValid.py` | Valid parentheses checker | 2 |
| `isvalidipv4.py` | Validate IPv4 address | 2 |
| `longestCommonPrefix.py` | Find longest common prefix in array of strings | 2 |
| `mergeTwoLists.py` | Merge two sorted lists | 1 |
| `mySqrt.py` | Calculate square root (integer part) | 2 |
| `removeDuplicates.py` | Remove duplicates from sorted array | 8 |
| `removeElement.py` | Remove all occurrences of element | 2 |
| `romanToInt.py` | Convert Roman numerals to integer | 2 |
| `twoSum.py` | Two Sum - Find indices that sum to target | 2 |

### Utility Functions (11 files)

| File | Function Description | Implementations |
|------|---------------------|----------------|
| `find_common.py` | Find common elements between two lists | 4 |
| `find_second_largest.py` | Find second largest element in list | 2 |
| `find_unique.py` | Find unique elements (union or difference) | 6 |
| `flatten_dict.py` | Flatten nested dictionary | 2 |
| `flatten_list.py` | Flatten nested list | 4 |
| `group_by_type.py` | Group numbers by even/odd | 2 |
| `merge_dict.py` | Merge dictionaries with value addition | 3 |
| `merge_list.py` | Merge and flatten nested lists | 3 |
| `most_frequent.py` | Find most frequent element | 2 |
| `process_data.py` | Process data - double even numbers | 3 |
| `return_smallest_key.py` | Return nth smallest value from dictionary | 2 |
| `sort_dict.py` | Sort dictionary by key or value | 4 |

## File Organization

Each file follows a consistent structure:

```python
# Problem: [Problem Name]
# [Problem Description]

# Implementation 1
def function_name():
    # Solution approach 1
    pass

# Implementation 2  
def function_name_v2():
    # Alternative solution approach
    pass

# Test cases with expected outputs
```

## Key Features

- **Multiple Solutions**: Many problems include different approaches (brute force, optimized, using different data structures)
- **Clear Documentation**: Each file starts with a problem description
- **Test Cases**: All functions include test cases with expected outputs
- **Consistent Naming**: Files are named after the main function for easy identification
- **Implementation Labels**: Multiple solutions are clearly labeled as "Implementation 1", "Implementation 2", etc.

## Common Problem Categories

### Array Problems
- Two Sum
- Remove Duplicates
- Remove Element
- Array Intersection
- Plus One

### String Problems
- Valid Parentheses
- Longest Common Prefix
- Roman to Integer
- Group Anagrams
- String Palindrome

### Mathematical Problems
- Palindrome Number
- Square Root
- Factorial
- Fibonacci Sequence

### Data Structure Problems
- Merge Two Sorted Lists
- Flatten Nested Structures
- Dictionary Operations

## Usage

Each file can be run independently:

```bash
python twoSum.py
python fibonacci.py
python flatten_list.py
```

## Algorithm Complexity

The implementations showcase various algorithmic approaches:
- **Brute Force**: Simple, readable solutions
- **Hash Tables**: O(1) lookup optimizations
- **Two Pointers**: Space-efficient array processing
- **Recursion**: Elegant solutions for nested structures
- **Set Operations**: Efficient duplicate handling

## Contributing

When adding new problems:
1. Create a separate file named after the main function
2. Include a clear problem description
3. Add multiple implementations where beneficial
4. Include test cases with expected outputs
5. Follow the established naming convention
