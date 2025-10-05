"""
Name: list_functions.py
Author: Joseph Freze
Created: 09/23/2025
Purpose: Demonstrate Python list functions and operators
"""

nums = [3, 41, 12, 9, 74, 15]

print(len(nums))
print(max(nums))
print(min(nums))
print(sum(nums))
print(sum(nums) / len(nums))
print(sorted(nums))

# The in operator tells you if your list or string contains an element
if 3 in nums:
    print("Your list contains the number 3.")

# The not in operator tells you if your list or string does not contain an element
if 0 not in nums:
    print("Your list has no zeroes.")
