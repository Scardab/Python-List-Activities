"""
Name: list_slicing_iteration.py
Author: Joseph Freze
Created: 09/23/2025
Purpose: Practice list slicing and loops
"""

# make a list with numbers from 1 to 10
numbers = list(range(1, 11))

# print the first 5 numbers
print(numbers[:5])

# print the last 3 numbers
print(numbers[-3:])

# loop through the whole list and print each number
for num in numbers:
    print(num)

# loop through and print only numbers bigger than 5
for num in numbers:
    if num > 5:
        print(num)
