# ============================================
# PYTHON: CONDITIONAL STATEMENTS, LISTS & TUPLES
# ============================================

print("=" * 60)
print("PYTHON: CONDITIONAL STATEMENTS, LISTS & TUPLES")
print("=" * 60)

# ============================================
# PART 1: CONDITIONAL STATEMENTS (IF, ELIF, ELSE)
# ============================================

print("\n" + "=" * 60)
print("PART 1: CONDITIONAL STATEMENTS")
print("=" * 60)

# ============================================
# 1.1: IF STATEMENT (Single Condition)
# ============================================
# PURPOSE: Execute code only if condition is TRUE
# SYNTAX: if condition:
# WHERE TO USE: Age verification, access control, simple checks
# WHY IMPORTANT: Foundation of decision-making in programs

print("\n1.1: IF STATEMENT (Single Condition)")
print("-" * 60)

age = 18
print(f"Age: {age}")

# Check if age is 18 or older
if age >= 18:
    print("You are eligible to vote!")  # Only prints if condition is TRUE

# Another example
marks = 85
if marks >= 80:
    print(f"Excellent! You scored {marks}. Grade: A")


# ============================================
# 1.2: IF-ELSE STATEMENT (Two Paths)
# ============================================
# PURPOSE: Execute one block if TRUE, another if FALSE
# SYNTAX: if condition:
#             (code when TRUE)
#         else:
#             (code when FALSE)
# WHERE TO USE: Pass/Fail decisions, Yes/No questions
# WHY IMPORTANT: Creates two alternate execution paths

print("\n1.2: IF-ELSE STATEMENT (Two Paths)")
print("-" * 60)

temperature = 25
print(f"Temperature: {temperature}°C")

if temperature > 30:
    print("It's very hot! Stay hydrated.")
else:
    print("Temperature is moderate. Comfortable weather.")

# Another example: Pass or Fail
marks = 45
print(f"\nMarks obtained: {marks}")

if marks >= 50:
    print("Result: PASS ✓")
else:
    print("Result: FAIL ✗")


# ============================================
# 1.3: IF-ELIF-ELSE STATEMENT (Multiple Conditions)
# ============================================
# PURPOSE: Check multiple conditions in sequence
# SYNTAX: if condition1:
#             (code if condition1 is TRUE)
#         elif condition2:
#             (code if condition2 is TRUE)
#         else:
#             (code if all above are FALSE)
# WHERE TO USE: Grade calculation, traffic lights, status checks
# WHY IMPORTANT: Handles multiple branches of logic

print("\n1.3: IF-ELIF-ELSE STATEMENT (Multiple Conditions)")
print("-" * 60)

# Example 1: Grade System
marks = 78
print(f"Marks obtained: {marks}")

if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

# Example 2: Traffic Light
print("\nTraffic Light System:")
light_color = "yellow"
print(f"Current light: {light_color}")

if light_color == "red":
    print("🛑 STOP! Do not cross.")
elif light_color == "yellow":
    print("🟡 WAIT! Prepare to stop or go.")
elif light_color == "green":
    print("🟢 GO! You can cross.")
else:
    print("Invalid light color!")


# ============================================
# 1.4: NESTED IF STATEMENTS
# ============================================
# PURPOSE: Use if statements inside other if statements
# WHERE TO USE: Complex decision trees, multi-level checks
# WHY IMPORTANT: Handles dependent conditions
# EXAMPLE: Check age AND license for driving eligibility

print("\n1.4: NESTED IF STATEMENTS")
print("-" * 60)

age = 20
has_license = True
print(f"Age: {age}, Has License: {has_license}")

if age >= 18:
    print("✓ Age requirement met (≥18)")
    if has_license:
        print("✓ License requirement met")
        print("✓ YOU CAN DRIVE!")
    else:
        print("✗ No valid license")
        print("✗ Cannot drive without license")
else:
    print("✗ Age requirement not met")
    print("✗ Must be at least 18 to drive")


# ============================================
# 1.5: LOGICAL OPERATORS (AND, OR, NOT)
# ============================================
# PURPOSE: Combine multiple conditions
# AND: All conditions must be TRUE
# OR: At least one condition must be TRUE
# NOT: Reverses the condition
# WHERE TO USE: Complex decision logic, filtering

print("\n1.5: LOGICAL OPERATORS (AND, OR, NOT)")
print("-" * 60)

# AND operator: All conditions must be TRUE
print("Example 1: AND Operator (All must be TRUE)")
age = 25
salary = 50000
print(f"Age: {age}, Salary: {salary}")

if age >= 21 and salary >= 30000:
    print("✓ Eligible for loan approval")
else:
    print("✗ Not eligible for loan")

# OR operator: At least one condition must be TRUE
print("\nExample 2: OR Operator (At least one TRUE)")
has_car = True
has_bike = False
print(f"Has Car: {has_car}, Has Bike: {has_bike}")

if has_car or has_bike:
    print("✓ You have a vehicle for transport")
else:
    print("✗ You don't have any vehicle")

# NOT operator: Reverses the condition
print("\nExample 3: NOT Operator (Reverses condition)")
is_raining = False
print(f"Is Raining: {is_raining}")

if not is_raining:
    print("Good news! No rain. You can go out safely.")
else:
    print("It's raining. Take umbrella!")


# ============================================
# PART 2: LISTS
# ============================================

print("\n" + "=" * 60)
print("PART 2: LISTS IN PYTHON")
print("=" * 60)

# ============================================
# 2.1: CREATING LISTS
# ============================================
# PURPOSE: Store multiple items in a single variable
# SYNTAX: list_name = [item1, item2, item3, ...]
# CHARACTERISTICS: Ordered, Mutable (changeable), Allow duplicates
# WHERE TO USE: Storing multiple values, arrays, collections
# WHY IMPORTANT: Core data structure for handling collections

print("\n2.1: CREATING LISTS")
print("-" * 60)

# Empty list
empty_list = []
print(f"Empty list: {empty_list}")

# List with strings
fruits = ["Apple", "Banana", "Orange", "Mango"]
print(f"Fruits list: {fruits}")

# List with numbers
numbers = [10, 20, 30, 40, 50]
print(f"Numbers list: {numbers}")

# List with mixed types (strings, numbers, etc.)
mixed_list = ["Ali", 25, 85.5, True, None]
print(f"Mixed list: {mixed_list}")

# Using list() constructor
new_list = list(range(1, 6))  # Creates [1, 2, 3, 4, 5]
print(f"List from range: {new_list}")


# ============================================
# 2.2: ACCESSING LIST ELEMENTS (INDEXING)
# ============================================
# PURPOSE: Get individual items from list using index
# INDEX: Starts at 0 (first item), -1 (last item)
# SYNTAX: list_name[index]
# WHERE TO USE: Getting specific values, first/last items

print("\n2.2: ACCESSING LIST ELEMENTS (INDEXING)")
print("-" * 60)

fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]
print(f"Fruits list: {fruits}")

# Positive indexing (0 = first item)
print(f"First fruit (index 0): {fruits[0]}")      # Apple
print(f"Second fruit (index 1): {fruits[1]}")     # Banana
print(f"Third fruit (index 2): {fruits[2]}")      # Orange

# Negative indexing (-1 = last item)
print(f"Last fruit (index -1): {fruits[-1]}")     # Grapes
print(f"Second last (index -2): {fruits[-2]}")    # Mango
print(f"Third last (index -3): {fruits[-3]}")     # Orange


# ============================================
# 2.3: LIST SLICING
# ============================================
# PURPOSE: Extract a portion of the list
# SYNTAX: list_name[start:end:step]
# WHERE TO USE: Getting sub-lists, every nth item

print("\n2.3: LIST SLICING")
print("-" * 60)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"Original list: {numbers}")

print(f"First 5 items [0:5]: {numbers[0:5]}")         # [0, 1, 2, 3, 4]
print(f"Items from index 2 to end [2:]: {numbers[2:]}")  # [2, 3, 4, 5, 6, 7, 8, 9]
print(f"Items from start to index 7 [:7]: {numbers[:7]}")  # [0, 1, 2, 3, 4, 5, 6]
print(f"Every 2nd item [::2]: {numbers[::2]}")      # [0, 2, 4, 6, 8]
print(f"Reversed list [::-1]: {numbers[::-1]}")     # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]


# ============================================
# 2.4: LIST PROPERTIES
# ============================================
# PURPOSE: Get information about the list
# WHERE TO USE: Checking size, searching items

print("\n2.4: LIST PROPERTIES")
print("-" * 60)

fruits = ["Apple", "Banana", "Orange", "Mango", "Banana"]
print(f"List: {fruits}")

# Length (number of items)
print(f"Length (number of items): {len(fruits)}")  # 5

# Check if item exists
print(f"'Apple' in list: {'Apple' in fruits}")  # True
print(f"'Grape' in list: {'Grape' in fruits}")  # False

# Count occurrences
print(f"'Banana' appears: {fruits.count('Banana')} times")  # 2

# Find index
print(f"Index of 'Orange': {fruits.index('Orange')}")  # 2


# ============================================
# 2.5: MODIFYING LISTS (Adding Items)
# ============================================
# PURPOSE: Add items to existing list
# METHODS: append(), insert(), extend()
# WHERE TO USE: Building lists dynamically

print("\n2.5: MODIFYING LISTS (Adding Items)")
print("-" * 60)

# append() - Add single item at end
fruits = ["Apple", "Banana"]
print(f"Original list: {fruits}")

fruits.append("Orange")
print(f"After append('Orange'): {fruits}")

fruits.append("Mango")
print(f"After append('Mango'): {fruits}")

# insert() - Add item at specific position
fruits.insert(1, "Grapes")  # Insert at index 1
print(f"After insert(1, 'Grapes'): {fruits}")

# extend() - Add multiple items
more_fruits = ["Kiwi", "Papaya"]
fruits.extend(more_fruits)
print(f"After extend(['Kiwi', 'Papaya']): {fruits}")


# ============================================
# 2.6: MODIFYING LISTS (Removing Items)
# ============================================
# PURPOSE: Remove items from list
# METHODS: remove(), pop(), del, clear()

print("\n2.6: MODIFYING LISTS (Removing Items)")
print("-" * 60)

# remove() - Remove by value
fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]
print(f"Original list: {fruits}")

fruits.remove("Banana")
print(f"After remove('Banana'): {fruits}")

# pop() - Remove by index (returns removed item)
fruits = ["Apple", "Banana", "Orange", "Mango"]
print(f"\nOriginal list: {fruits}")

removed = fruits.pop(1)  # Remove index 1
print(f"After pop(1): {fruits}")
print(f"Removed item: {removed}")

# del - Delete by index
fruits = ["Apple", "Banana", "Orange", "Mango"]
print(f"\nOriginal list: {fruits}")

del fruits[2]
print(f"After del fruits[2]: {fruits}")

# clear() - Remove all items
fruits = ["Apple", "Banana"]
print(f"\nOriginal list: {fruits}")
fruits.clear()
print(f"After clear(): {fruits}")


# ============================================
# 2.7: LIST OPERATIONS
# ============================================
# PURPOSE: Modify list values, sort, reverse
# WHERE TO USE: Data organization, updates

print("\n2.7: LIST OPERATIONS")
print("-" * 60)

# Change item value
numbers = [10, 20, 30, 40, 50]
print(f"Original list: {numbers}")

numbers[2] = 35  # Change index 2
print(f"After changing index 2 to 35: {numbers}")

# sort() - Sort in ascending order
numbers = [50, 10, 40, 20, 30]
print(f"\nOriginal list: {numbers}")

numbers.sort()
print(f"After sort(): {numbers}")

# reverse() - Reverse order
numbers = [1, 2, 3, 4, 5]
print(f"\nOriginal list: {numbers}")

numbers.reverse()
print(f"After reverse(): {numbers}")


# ============================================
# 2.8: LOOPING THROUGH LISTS
# ============================================
# PURPOSE: Process each item in list
# WHERE TO USE: Data processing, calculations, displays

print("\n2.8: LOOPING THROUGH LISTS")
print("-" * 60)

# Using for loop
fruits = ["Apple", "Banana", "Orange", "Mango"]
print(f"List: {fruits}")
print("Printing each fruit:")

for fruit in fruits:
    print(f"  - {fruit}")

# Loop with index
print("\nWith index:")
for index, fruit in enumerate(fruits):
    print(f"  Index {index}: {fruit}")

# Calculate sum
numbers = [10, 20, 30, 40, 50]
print(f"\nNumbers list: {numbers}")

total = sum(numbers)
print(f"Sum: {total}")

average = total / len(numbers)
print(f"Average: {average}")


# ============================================
# PART 3: TUPLES
# ============================================

print("\n" + "=" * 60)
print("PART 3: TUPLES IN PYTHON")
print("=" * 60)

# ============================================
# 3.1: CREATING TUPLES
# ============================================
# PURPOSE: Store multiple items in immutable (unchangeable) collection
# SYNTAX: tuple_name = (item1, item2, item3, ...)
# CHARACTERISTICS: Ordered, Immutable (cannot change), Allow duplicates
# DIFFERENCE FROM LISTS: Tuples use () and are immutable
# WHERE TO USE: Fixed data, function returns, dictionary keys
# WHY IMPORTANT: Faster than lists, safe from accidental changes

print("\n3.1: CREATING TUPLES")
print("-" * 60)

# Empty tuple
empty_tuple = ()
print(f"Empty tuple: {empty_tuple}")

# Single item tuple (need comma!)
single_item = (42,)
print(f"Single item tuple: {single_item}")

# Tuple with multiple items
colors = ("Red", "Green", "Blue", "Yellow")
print(f"Colors tuple: {colors}")

# Tuple with numbers
coordinates = (10, 20, 30)
print(f"Coordinates tuple: {coordinates}")

# Tuple with mixed types
mixed_tuple = ("Ali", 25, 85.5, True)
print(f"Mixed tuple: {mixed_tuple}")

# Without parentheses (also tuple)
implicit_tuple = 1, 2, 3, 4, 5
print(f"Implicit tuple: {implicit_tuple}")


# ============================================
# 3.2: ACCESSING TUPLE ELEMENTS
# ============================================
# PURPOSE: Get items from tuple using index
# SYNTAX: tuple_name[index]
# WHERE TO USE: Same as list indexing

print("\n3.2: ACCESSING TUPLE ELEMENTS")
print("-" * 60)

fruits = ("Apple", "Banana", "Orange", "Mango")
print(f"Tuple: {fruits}")

print(f"First item: {fruits[0]}")      # Apple
print(f"Second item: {fruits[1]}")     # Banana
print(f"Last item: {fruits[-1]}")      # Mango
print(f"Second last: {fruits[-2]}")    # Orange


# ============================================
# 3.3: TUPLE SLICING
# ============================================
# PURPOSE: Extract portion of tuple
# SYNTAX: tuple_name[start:end:step]

print("\n3.3: TUPLE SLICING")
print("-" * 60)

numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
print(f"Original tuple: {numbers}")

print(f"First 5 items [0:5]: {numbers[0:5]}")      # (0, 1, 2, 3, 4)
print(f"Every 2nd item [::2]: {numbers[::2]}")     # (0, 2, 4, 6, 8)
print(f"Reversed [::-1]: {numbers[::-1]}")         # (9, 8, 7, 6, 5, 4, 3, 2, 1, 0)


# ============================================
# 3.4: TUPLE PROPERTIES
# ============================================
# PURPOSE: Get information about tuple
# WHERE TO USE: Checking size, searching

print("\n3.4: TUPLE PROPERTIES")
print("-" * 60)

colors = ("Red", "Green", "Blue", "Red", "Red")
print(f"Tuple: {colors}")

print(f"Length: {len(colors)}")                    # 5
print(f"'Red' in tuple: {'Red' in colors}")        # True
print(f"'Yellow' in tuple: {'Yellow' in colors}")  # False
print(f"Count of 'Red': {colors.count('Red')}")    # 3
print(f"Index of 'Blue': {colors.index('Blue')}")  # 2


# ============================================
# 3.5: TUPLES ARE IMMUTABLE
# ============================================
# PURPOSE: Show that tuples cannot be changed
# WHY IMPORTANT: Ensures data safety and integrity

print("\n3.5: TUPLES ARE IMMUTABLE (Cannot be changed)")
print("-" * 60)

coordinates = (10, 20, 30)
print(f"Original tuple: {coordinates}")

# Try to change (this will cause error)
try:
    coordinates[0] = 15
except TypeError as e:
    print(f"❌ ERROR: Cannot modify tuple: {e}")

# Correct way: create new tuple
print("\nCorrect way - Create new tuple:")
old_tuple = (10, 20, 30)
new_tuple = (15, 20, 30)
print(f"Old tuple: {old_tuple}")
print(f"New tuple: {new_tuple}")


# ============================================
# 3.6: LOOPING THROUGH TUPLES
# ============================================
# PURPOSE: Process each item in tuple
# WHERE TO USE: Same as lists

print("\n3.6: LOOPING THROUGH TUPLES")
print("-" * 60)

colors = ("Red", "Green", "Blue")
print(f"Tuple: {colors}")
print("Looping through tuple:")

for color in colors:
    print(f"  - {color}")

# With index
print("\nWith index:")
for i, color in enumerate(colors):
    print(f"  {i}: {color}")


# ============================================
# 3.7: TUPLE UNPACKING
# ============================================
# PURPOSE: Assign tuple elements to separate variables
# WHERE TO USE: Function returns, swapping values

print("\n3.7: TUPLE UNPACKING")
print("-" * 60)

# Unpack tuple to variables
point = (10, 20, 30)
x, y, z = point
print(f"Tuple: {point}")
print(f"Unpacked: x={x}, y={y}, z={z}")

# Swapping values using tuple unpacking
a = 5
b = 10
print(f"\nBefore swap: a={a}, b={b}")

a, b = b, a  # Swap
print(f"After swap: a={a}, b={b}")


# ============================================
# COMPARISON: LISTS vs TUPLES
# ============================================

print("\n" + "=" * 60)
print("COMPARISON: LISTS vs TUPLES")
print("=" * 60)
print("-" * 60)
print(f"{'Feature':<20} {'Lists':<25} {'Tuples':<25}")
print("-" * 60)
print(f"{'Syntax':<20} {'[1, 2, 3]':<25} {'(1, 2, 3)':<25}")
print(f"{'Mutable':<20} {'Yes (changeable)':<25} {'No (immutable)':<25}")
print(f"{'Speed':<20} {'Slower':<25} {'Faster':<25}")
print(f"{'Use as key':<20} {'No':<25} {'Yes (in dict)':<25}")
print(f"{'Memory':<20} {'More':<25} {'Less':<25}")
print(f"{'Methods':<20} {'append, remove, etc':<25} {'count, index':<25}")
print("-" * 60)


# ============================================
# PRACTICAL EXAMPLES
# ============================================

print("\n" + "=" * 60)
print("PRACTICAL EXAMPLES")
print("=" * 60)

# Example 1: Student Management
print("\nExample 1: Student Management System")
print("-" * 60)

student_name = "Ali Khan"
student_id = 12345
grades = [85, 90, 78, 92, 88]
print(f"Name: {student_name}")
print(f"ID: {student_id}")
print(f"Grades: {grades}")
print(f"Average: {sum(grades) / len(grades):.2f}")

if sum(grades) / len(grades) >= 80:
    print("Status: Excellent performance! 🌟")
else:
    print("Status: Good performance! ✓")


# Example 2: Shopping List
print("\nExample 2: Shopping List Management")
print("-" * 60)

shopping_list = ["Milk", "Bread", "Eggs"]
print(f"Original list: {shopping_list}")

shopping_list.append("Butter")
shopping_list.append("Cheese")
print(f"After adding items: {shopping_list}")

shopping_list.remove("Bread")
print(f"After removing 'Bread': {shopping_list}")

print("Final shopping list:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")


# Example 3: RGB Color Tuple (Immutable coordinates)
print("\nExample 3: RGB Color Using Tuple")
print("-" * 60)

red_color = (255, 0, 0)
green_color = (0, 255, 0)
blue_color = (0, 0, 255)

print(f"Red:   RGB{red_color}")
print(f"Green: RGB{green_color}")
print(f"Blue:  RGB{blue_color}")

# Tuple unpacking
r, g, b = red_color
print(f"\nRed color components: R={r}, G={g}, B={b}")


print("\n" + "=" * 60)
print("END OF TUTORIAL")
print("=" * 60)