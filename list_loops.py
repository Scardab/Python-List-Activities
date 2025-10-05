"""
Name: list_loops.py
Author: Joseph Freze
Created: 09/23/2025
Purpose: Practice iterating through lists and modifying their values
"""

# Define a list of numbers: 1, 3, 5
numbers = [1, 3, 5]

# Iterate through each number in the list and print it
for number in numbers:
    print(f"{number}")

# Iterate through the indices of the list using a for loop
for i in range(len(numbers)):
    # Multiply each number in the list by 2
    numbers[i] = numbers[i] * 2

    # Print the modified numbers along with their respective indices
    print(f"{i + 1}. {numbers[i]}")
