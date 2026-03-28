# =============================
# Conditional Statements in Python
# =============================
# Conditional statements let you execute code only if certain conditions are met.
# Common statements: if, elif, else
# =============================
# FULL EXPLANATION: CONDITIONAL STATEMENTS IN PYTHON
# =============================
# Conditional statements are used to perform different actions based on different conditions.
# They allow your program to make decisions and execute certain code only when specific conditions are true.
# The main keywords are: if, elif, and else.
#
# Syntax:
# if condition:
#     # code to execute if condition is True
# elif another_condition:
#     # code to execute if another_condition is True
# else:
#     # code to execute if none of the above conditions are True
#
# How it works:
# - The 'if' statement checks a condition. If it is True, the indented code block runs.
# - If the 'if' condition is False, Python checks any 'elif' (else if) conditions in order.
# - If none of the 'if' or 'elif' conditions are True, the 'else' block runs (if present).
#
# Example 1: Simple if-else
#
age = 16
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")
# Output: You are a minor.
#
# Example 2: if-elif-else chain
#
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: D or below")
# Output: Grade: B
#
# Example 3: Nested if statements
#
number = 10
if number > 0:
    print("Positive number")
    if number % 2 == 0:
        print("Even number")
    else:
        print("Odd number")
else:
    print("Zero or negative number")
# Output:
# Positive number
# Even number
#
# Why use conditional statements?
# - To control the flow of your program based on data or user input
# - To validate input (e.g., check if a password is correct)
# - To implement logic for games, applications, and more
#
# Where are they useful?
# - Login systems (check username/password)
# - Menus (choose what to do next)
# - Data validation (check if input is valid)
# - Any situation where you need to make a decision in code
#
# Best practices:
# - Use clear, readable conditions
# - Use elif for multiple exclusive options
# - Use else for a default/fallback action
# - Indent code blocks properly (Python uses indentation to define code blocks)

# Use cases: decision making, validation, branching logic, etc.

# =============================
# Lists in Python
# =============================
# Lists are mutable (changeable) collections of items, ordered and can store any data type.

fruits = ["apple", "banana", "cherry"]  # Creating a list
print(f"First fruit: {fruits[0]}")  # Accessing by index (0-based)

fruits.append("orange")  # Adding an item
print(f"After append: {fruits}")

fruits[1] = "blueberry"  # Changing an item
print(f"After change: {fruits}")

# Lists are useful for storing sequences of items that may change, like a shopping cart.

# =============================
# Tuples in Python
# =============================
# Tuples are immutable (unchangeable) collections of items, ordered and can store any data type.

person = ("Alice", 30, "Engineer")  # Creating a tuple
print(f"Name: {person[0]}")  # Accessing by index

# person[1] = 31  # This will cause an error because tuples cannot be changed

# Tuples are useful for fixed data, like coordinates or records that shouldn't change.

# =============================
# Summary Table (for reference)
# =============================
# | Feature      | List                | Tuple                |
# |--------------|---------------------|----------------------|
# | Syntax       | []                  | ()                   |
# | Mutable      | Yes                 | No                   |
# | Use Case     | Changeable data     | Fixed data           |
# | Example      | ["a", "b"]           | ("a", "b")           |

# Practical Usage:
# - Conditional statements: Use for decision-making (e.g., login validation, menu selection)
# - Lists: Use for collections that change (e.g., dynamic data, user input)
# - Tuples: Use for fixed collections (e.g., database records, coordinates)
