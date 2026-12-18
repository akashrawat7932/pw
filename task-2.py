# The user wants to solve the assignment questions contained in the selected PDF file 07 Feb_Assignment_DSM.pdf.

# Here are the step-by-step solutions for the assignment questions in Python:-----
# Q1. Password Validation Function
import re

def check_password(password: str) -> str:
    # 1. Check length
    if len(password) != 10:
        return "Invalid Password"
    
    # 2. Count uppercase, lowercase, numbers, and special characters
    uppercase_count = len(re.findall(r'[A-Z]', password))
    lowercase_count = len(re.findall(r'[a-z]', password))
    digit_count = len(re.findall(r'[0-9]', password))
    special_count = len(re.findall(r'[^A-Za-z0-9]', password))
    
    # 3. Validate conditions
    # Guidelines:
    # - At least two uppercase letters
    # - At least two lowercase letters
    # - At least one number
    # - At least three special characters
    if (uppercase_count >= 2 and 
        lowercase_count >= 2 and 
        digit_count >= 1 and 
        special_count >= 3):
        return "Valid Password"
    else:
        return "Invalid Password"

# Example Usage:
print(check_password("ABcd1!@#xy"))  # Output: Valid Password
print(check_password("Password123"))  # Output: Invalid Password

#Q2. Solving specific problems using Lambda, Filter, Map, and List Comprehension
#1. Check if the string starts with a particular letter
starts_with_letter = lambda string, letter: string.startswith(letter)

# Example Usage:
print(starts_with_letter("Python", "P"))  # Output: True
print(starts_with_letter("Data Science", "P"))  # Output: False
#2. Check if the string is numeric
is_numeric = lambda string: string.isnumeric()

# Example Usage:
print(is_numeric("12345"))  # Output: True
print(is_numeric("abc123"))  # Output: False
#3. Sort a list of tuples having fruit names and their quantity
fruits = [("mango", 99), ("orange", 80), ("grapes", 1000)]

# Sorting by quantity (second element of tuple)
sorted_fruits = sorted(fruits, key=lambda x: x[1])

print(sorted_fruits)  
# Output: [('orange', 80), ('mango', 99), ('grapes', 1000)]
#4. Find the squares of numbers from 1 to 10
squares = list(map(lambda x: x**2, range(1, 11)))
# Or using List Comprehension:
# squares = [x**2 for x in range(1, 11)]

print(squares)  
# Output: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
#5. Find the cube root of numbers from 1 to 10
cube_roots = list(map(lambda x: x**(1/3), range(1, 11)))

print(cube_roots)
#6. Check if a given number is even
is_even = lambda x: x % 2 == 0

# Example Usage:
print(is_even(4))  # Output: True
print(is_even(7))  # Output: False
#7. Filter odd numbers from the given list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

print(odd_numbers)  
# Output: [1, 3, 5, 7, 9]
#8. Sort a list of integers into positive and negative integers lists [1, 2, 3, 4, 5, 6, -1, -2, -3, -4, -5, 0]
numbers_list = [1, 2, 3, 4, 5, 6, -1, -2, -3, -4, -5, 0]

positive_numbers = [x for x in numbers_list if x > 0]
negative_numbers = [x for x in numbers_list if x < 0]

print("Positive Numbers:", positive_numbers)  
# Output: [1, 2, 3, 4, 5, 6]

print("Negative Numbers:", negative_numbers)  
# Output: [-1, -2, -3, -4, -5]
