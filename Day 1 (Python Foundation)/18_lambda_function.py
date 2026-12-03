"""A lambda function in Python is a small, anonymous (unnamed) function written in a single line.
It can take any number of arguments, but it can only contain one single expression, which is automatically evaluated and returned without needing the return keyword."""

# BASIC SYNTAX
# lambda arguments : expression
"""
1. Regular def Function vs. lambda Function

Suppose you want a quick function to add 10 to a number or multiply two numbers:
"""
# Normal Function (def):
def add(a, b):
    return a + b

print(add(5, 3))  # Output: 8

# Lambda Function (1 line):
add = lambda a, b: a + b

print(add(5, 3))  # Output: 8

"""
2. Where lambda Shines: Inside map(), filter(), and sorted()

You rarely assign a lambda to a variable like above. Instead, lambda is mainly used as a quick, throwaway function passed directly into other functions:

A. With filter() (Keep items matching a condition)

"""
# Filter out negative numbers from a list:

nums = [1, -8, 2, -9, 3, 4]
# Keep only numbers greater than 0
positives = list(filter(lambda n: n > 0, nums))
print(positives)  # Output: [1, 2, 3, 4]

"""B. With map() (Transform every item in a list)"""
# Apply a 10% discount to a list of prices:
prices = [100, 250, 500]
# Multiply each price by 0.9
discounted = list(map(lambda p: p * 0.9, prices))
print(discounted)  # Output: [90.0, 225.0, 450.0]

"""C. With sorted() (Custom sorting)"""
# Sort a list of students by their marks (the second item in each tuple) instead of their names:
students = [("Saran", 85), ("Priya", 95), ("Bala", 72)]

# Sort using index 1 (marks) as the key
ranked = sorted(students, key=lambda x: x[1], reverse=True)

print(ranked)  # Output: [('Priya', 95), ('Saran', 85), ('Bala', 72)]
