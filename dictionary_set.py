# =============================
# DICTIONARIES AND SETS IN PYTHON
# =============================

# =============================
# 1. DICTIONARIES
# =============================
# A dictionary is a mutable, unordered collection of key-value pairs.
# Dictionaries are defined with curly braces {} and use colons (:) to separate keys from values.
# Keys must be unique and immutable (strings, numbers, tuples).
# Values can be any data type (strings, numbers, lists, other dictionaries, etc.).

# Example 1: Create a dictionary
print("=== Creating Dictionaries ===")
student = {
    "name": "Alice",
    "age": 20,
    "grade": "A",
    "city": "New York"
}
print(student)  # {'name': 'Alice', 'age': 20, 'grade': 'A', 'city': 'New York'}

# Example 2: Access dictionary values using keys
print("\n=== Accessing Dictionary Values ===")
print(student["name"])      # Alice
print(student["age"])       # 20
print(student.get("grade")) # A
print(student.get("address", "Not found"))  # Not found (default value if key doesn't exist)

# Example 3: Add new key-value pairs
print("\n=== Adding to Dictionary ===")
student["email"] = "alice@example.com"  # Add new key-value pair
student["phone"] = "123-456-7890"
print(student)

# Example 4: Update existing values
print("\n=== Updating Dictionary Values ===")
student["age"] = 21  # Update age from 20 to 21
student.update({"grade": "A+", "gpa": 3.9})  # Update multiple values
print(student)

# Example 5: Remove items from dictionary
print("\n=== Removing from Dictionary ===")
del student["phone"]  # Delete specific key
student.pop("email")  # Remove key and return its value
print(student)

# Example 6: Check if key exists
print("\n=== Check if Key Exists ===")
if "name" in student:
    print("Name exists in dictionary")
if "phone" not in student:
    print("Phone does not exist")

# Example 7: Get all keys, values, and items
print("\n=== Dictionary Keys, Values, and Items ===")
print(f"Keys: {student.keys()}")        # dict_keys(['name', 'age', 'grade', 'city', 'gpa'])
print(f"Values: {student.values()}")    # dict_values(['Alice', 21, 'A+', 'New York', 3.9])
print(f"Items: {student.items()}")      # dict_items([('name', 'Alice'), ...])

# Example 8: Loop through dictionary
print("\n=== Loop Through Dictionary ===")
for key in student:
    print(f"{key}: {student[key]}")

for key, value in student.items():
    print(f"{key}: {value}")

# Example 9: Dictionary with different data types
print("\n=== Dictionary with Mixed Data Types ===")
person = {
    "name": "Bob",
    "age": 25,
    "hobbies": ["reading", "gaming", "coding"],  # List as value
    "address": {
        "street": "123 Main St",
        "city": "Boston"
    }  # Dictionary as value
}
print(person)
print(f"First hobby: {person['hobbies'][0]}")  # reading
print(f"City: {person['address']['city']}")    # Boston

# Example 10: Practical use case - Store phone book
print("\n=== Phone Book Example ===")
phone_book = {
    "Alice": "123-456-7890",
    "Bob": "098-765-4321",
    "Charlie": "555-1234"
}
print(f"Alice's phone: {phone_book['Alice']}")
phone_book["David"] = "555-5678"  # Add new contact
print(phone_book)

# =============================
# 2. SETS
# =============================
# A set is a mutable, unordered collection of unique elements.
# Sets are defined with curly braces {} but without key-value pairs.
# Sets do NOT contain duplicate elements.
# Sets do NOT maintain order (not indexed).
# Sets are useful for removing duplicates and checking membership.

# Example 1: Create a set
print("\n=== Creating Sets ===")
colors = {"red", "blue", "green"}
print(colors)  # {'red', 'blue', 'green'} (order may vary)

numbers = {1, 2, 3, 4, 5}
print(numbers)

# Example 2: Create set from list (removes duplicates)
print("\n=== Converting List to Set ===")
list_with_duplicates = [1, 2, 2, 3, 3, 3, 4, 5, 5]
unique_numbers = set(list_with_duplicates)
print(f"Original list: {list_with_duplicates}")
print(f"As set: {unique_numbers}")  # {1, 2, 3, 4, 5}

# Example 3: Add elements to set
print("\n=== Adding to Set ===")
colors.add("yellow")  # Add single element
print(colors)

colors.update(["orange", "purple"])  # Add multiple elements
print(colors)

# Example 4: Remove elements from set
print("\n=== Removing from Set ===")
colors.remove("red")      # Remove specific element (error if not found)
colors.discard("yellow")  # Remove specific element (no error if not found)
pop_color = colors.pop()  # Remove and return arbitrary element
print(colors)

# Example 5: Check membership in set
print("\n=== Check Membership in Set ===")
if "blue" in colors:
    print("Blue is in the set")
if "red" not in colors:
    print("Red is not in the set")

# Example 6: Set operations - Union (combine sets)
print("\n=== Set Union ===")
set_a = {1, 2, 3}
set_b = {3, 4, 5}
union_result = set_a | set_b  # or set_a.union(set_b)
print(f"Union: {union_result}")  # {1, 2, 3, 4, 5}

# Example 7: Set operations - Intersection (common elements)
print("\n=== Set Intersection ===")
intersection_result = set_a & set_b  # or set_a.intersection(set_b)
print(f"Intersection: {intersection_result}")  # {3}

# Example 8: Set operations - Difference (elements in first set but not in second)
print("\n=== Set Difference ===")
difference_result = set_a - set_b  # or set_a.difference(set_b)
print(f"Difference: {difference_result}")  # {1, 2}

# Example 9: Set operations - Symmetric Difference (elements in either set but not both)
print("\n=== Set Symmetric Difference ===")
sym_diff = set_a ^ set_b  # or set_a.symmetric_difference(set_b)
print(f"Symmetric Difference: {sym_diff}")  # {1, 2, 4, 5}

# Example 10: Check subset and superset
print("\n=== Subset and Superset ===")
set_x = {1, 2}
set_y = {1, 2, 3, 4}
print(f"Is {set_x} a subset of {set_y}? {set_x.issubset(set_y)}")          # True
print(f"Is {set_y} a superset of {set_x}? {set_y.issuperset(set_x)}")      # True
print(f"Are sets disjoint? {set_x.isdisjoint({5, 6})}")                    # True

# Example 11: Practical use case - Remove duplicates from list
print("\n=== Remove Duplicates ===")
student_ids = [101, 102, 101, 103, 102, 104]
unique_ids = list(set(student_ids))  # Convert to set then back to list
print(f"Original: {student_ids}")
print(f"Unique: {unique_ids}")

# Example 12: Practical use case - Find common interests
print("\n=== Common Interests ===")
alice_interests = {"reading", "gaming", "coding", "music"}
bob_interests = {"gaming", "sports", "coding", "movies"}
common = alice_interests & bob_interests
print(f"Alice's interests: {alice_interests}")
print(f"Bob's interests: {bob_interests}")
print(f"Common interests: {common}")  # {'gaming', 'coding'}

# =============================
# 3. DICTIONARY VS SET
# =============================
print("\n=== Dictionary vs Set ===")
# Dictionary: key-value pairs, keys are unique
my_dict = {"name": "Alice", "age": 20}  # Stores data with meaningful keys
print(f"Dictionary: {my_dict}")

# Set: unique values only, no keys
my_set = {"Alice", 20, "Bob", 25}  # Stores unique values without keys
print(f"Set: {my_set}")

# =============================
# 4. IMMUTABLE VS MUTABLE
# =============================
print("\n=== Immutable vs Mutable ===")
# Dictionaries are MUTABLE (can change)
dict1 = {"a": 1, "b": 2}
dict1["c"] = 3  # Can add new key-value
dict1["a"] = 10  # Can change value
print(f"Dictionary (mutable): {dict1}")

# Sets are MUTABLE (can change)
set1 = {1, 2, 3}
set1.add(4)  # Can add elements
set1.remove(1)  # Can remove elements
print(f"Set (mutable): {set1}")

# But you CAN'T use mutable objects (lists, dicts, sets) as dictionary keys or set elements
# my_dict = {[1, 2]: "value"}  # ERROR: lists can't be keys
# my_set = {[1, 2], 3}  # ERROR: lists can't be in sets

print("\n=== All examples completed ===")
