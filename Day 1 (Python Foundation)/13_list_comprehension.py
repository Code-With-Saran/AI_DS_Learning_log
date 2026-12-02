"""List comprehension is a concise, single-line shortcut in Python for creating a new list from an existing iterable (like a list, string, or range).
Instead of writing a multi-line for loop with .append(), you pack the loop and optional conditions inside square brackets []."""

# basic syntax
# new_list = [expression for item in iterable if condition]
"""• expression: What you want to do to each item (e.g., x * 2, name.upper()).
   • for item in iterable: The loop going through your data.
   • if condition (optional): A filter to include only specific items."""




# without list comprehension
songs = ["tamil", "english", "hindi", "malayalam"]
upper_songs = []

for s in songs:
    upper_songs.append(s.upper())

print(upper_songs)  # ['TAMIL', 'ENGLISH', 'HINDI', 'MALAYALAM']


# with list compresension 
songs = ["tamil", "english", "hindi", "malayalam"]
upper_songs = [s.upper() for s in songs] # in this line i use list comprehension to do this in less line of code

print(upper_songs)  # ['TAMIL', 'ENGLISH', 'HINDI', 'MALAYALAM']

# 1. Filtering Items with an if Condition
"""Suppose you have a list of numbers (like in your earlier continue script) and only want to keep the positive numbers:"""

num = [1, -8, 2, -9, 3, 4, 5, 6, 7]

# Keep 'n' ONLY if 'n > 0'
positive_nums = [n for n in num if n > 0]

print(positive_nums)  # [1, 2, 3, 4, 5, 6, 7]

# 2. Using if-else Inside a List Comprehension
"""If you want to transform items differently based on a condition (instead of filtering them out), the if-else goes before the for loop:"""
marks = [92, 45, 78, 30, 65]

# Label each mark as "Pass" or "Fail"
results = ["Pass" if m >= 50 else "Fail" for m in marks]

print(results)  # ['Pass', 'Fail', 'Pass', 'Fail', 'Pass']




"""IMPORTANT NOTE: 
When to Use It

• Use it when your logic is simple and fits cleanly on one readable line.
• Stick to a normal for loop if you have complex nested logic, multiple elif checks, or side effects (like printing inside the loop)."""

