# ============================================
# 1. CREATING STRINGS
# ============================================

# Single quotes
name1 = 'Python'

# Double quotes
name2 = "Python"

# Triple quotes (for multi-line strings)
description = """
This is a multi-line string.
It can span across multiple lines.
Perfect for descriptions.
"""

print("1. String Creation:")
print(name1)
print(name2)
print(description)


# ============================================
# 2. STRING INDEXING (Accessing characters)
# ============================================

text = "PYTHON"
print("\n2. String Indexing:")
print(f"First character: {text[0]}")      # P
print(f"Last character: {text[-1]}")      # N
print(f"Second character: {text[1]}")     # Y


# ============================================
# 3. STRING SLICING (Get parts of string)
# ============================================

text = "Hello World"
print("\n3. String Slicing:")
print(f"First 5 characters: {text[0:5]}")      # Hello
print(f"From index 6 onwards: {text[6:]}")     # World
print(f"Every 2nd character: {text[::2]}")     # HloWrd


# ============================================
# 4. STRING LENGTH
# ============================================

text = "Python"
print("\n4. String Length:")
print(f"Length of '{text}': {len(text)}")  # 6


# ============================================
# 5. STRING CONCATENATION
# ============================================

first = "Hello"
second = "World"
print("\n5. String Concatenation:")
print(f"Using +: {first + ' ' + second}")
print(f"Using f-string: {first} {second}")


# ============================================
# 6. STRING REPETITION
# ============================================

text = "Ha"
print("\n6. String Repetition:")
print(f"Repeat 5 times: {text * 5}")  # HaHaHaHaHa


# ============================================
# 7. STRING METHODS (Important!)
# ============================================

text = "  Hello World  "
print("\n7. String Methods:")

# Remove spaces
print(f"strip(): '{text.strip()}'")              # Remove leading/trailing spaces
print(f"lstrip(): '{text.lstrip()}'")            # Remove left spaces
print(f"rstrip(): '{text.rstrip()}'")            # Remove right spaces

# Case conversion
print(f"lower(): {text.lower()}")                # Convert to lowercase
print(f"upper(): {text.upper()}")                # Convert to uppercase
print(f"capitalize(): {text.capitalize()}")      # First char uppercase
print(f"title(): {text.title()}")                # Each word capitalized

# Finding & replacing
print(f"find(): {text.find('World')}")           # Position of 'World'
print(f"replace(): {text.replace('World', 'Python')}")

# Checking content
text2 = "12345"
print(f"isdigit(): {text2.isdigit()}")           # Check if all digits
print(f"isalpha(): {'Hello'.isalpha()}")         # Check if all letters
print(f"isalnum(): {'Hello123'.isalnum()}")      # Check if alphanumeric


# ============================================
# 8. STRING SPLITTING & JOINING
# ============================================

text = "apple,banana,orange"
print("\n8. String Splitting & Joining:")
fruits = text.split(",")
print(f"split(): {fruits}")

joined = "-".join(fruits)
print(f"join(): {joined}")


# ============================================
# 9. STRING FORMATTING
# ============================================

name = "Abrar"
age = 20
score = 95.5

print("\n9. String Formatting:")

# f-string (Best & Modern)
print(f"Name: {name}, Age: {age}")

# format() method
print("Name: {}, Score: {}".format(name, score))

# Old % method (not recommended)
print("Name: %s, Age: %d" % (name, age))

# With precision
print(f"Score: {score:.1f}")


# ============================================
# 10. STRING IMMUTABILITY
# ============================================

text = "Python"
print("\n10. String Immutability:")
print(f"Original: {text}")
# text[0] = 'J'  # This will cause an ERROR!
# Instead, create a new string:
text = "J" + text[1:]
print(f"Modified: {text}")


# ============================================
# 11. CHECKING IF CHARACTER EXISTS
# ============================================

text = "Python Programming"
print("\n11. Checking Character Existence:")
print(f"'P' in text: {'P' in text}")           # True
print(f"'Java' in text: {'Java' in text}")     # False


# ============================================
# 12. LOOP THROUGH STRING
# ============================================

text = "Python"
print("\n12. Loop Through String:")
for char in text:
    print(char, end=" ")  # P y t h o n
print()


# ============================================
# 13. PRACTICAL EXAMPLES
# ============================================

print("\n13. Practical Examples:")

# Count vowels
text = "Hello World"
vowels = "aeiouAEIOU"
count = sum(1 for char in text if char in vowels)
print(f"Vowels in '{text}': {count}")

# Reverse a string
text = "Python"
reversed_text = text[::-1]
print(f"Reverse of '{text}': {reversed_text}")

# Check palindrome
text = "racecar"
is_palindrome = text == text[::-1]
print(f"Is '{text}' a palindrome? {is_palindrome}")


"""
Summary Table
Operation	Example	Result
Create	s = "Hello"	String variable
Index	s[0]	"H"
Slice	s[1:4]	"ell"
Length	len(s)	5
Concatenate	s + "!"	"Hello!"
Repeat	s * 2	"HelloHello"
uppercase	s.upper()	"HELLO"
lowercase	s.lower()	"hello"
Replace	s.replace("H","J")	"Jello"
Split	"a-b".split("-")	["a", "b"]
Find	s.find("l")	2


Key Points to Remember
Strings are immutable - once created, you can't change them
Indexing starts at 0 - first character is at index 0
Use f-strings - they're modern and readable
String methods - strip(), upper(), replace(), split(), join() are most common
Slicing is powerful - use [start:end:step] syntax
"""