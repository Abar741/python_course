# =============================
# LOOPS IN PYTHON - Complete Guide
# =============================
# Loops allow you to execute code repeatedly without writing it multiple times.
# There are two main types of loops: for loops and while loops.

# =============================
# 1. FOR LOOPS
# =============================
# A for loop iterates through a sequence (list, tuple, string, range, etc.)

# Example 1: Loop through a list
print("=== for loop with list ===")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)  # Prints each fruit one by one

# Example 2: Loop through a string
print("\n=== for loop with string ===")
text = "Python"
for letter in text:
    print(letter)  # Prints each letter

# Example 3: Loop with range()
# range(start, stop, step) - produces numbers from start to stop-1
print("\n=== for loop with range ===")
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

print("\n=== for loop with range (custom) ===")
for i in range(1, 6):  # 1 to 5
    print(i)

print("\n=== for loop with range (step) ===")
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i)

# Example 4: Loop with index using enumerate()
print("\n=== for loop with enumerate ===")
colors = ["red", "blue", "green"]
for index, color in enumerate(colors):
    print(f"Index {index}: {color}")

# Example 5: Nested loops (loop inside loop)
print("\n=== nested for loops ===")
for i in range(3):  # Outer loop: 3 times
    for j in range(2):  # Inner loop: 2 times for each outer iteration
        print(f"i={i}, j={j}")

# Example 6: Loop with break (exit the loop)
print("\n=== for loop with break ===")
for i in range(10):
    if i == 5:
        break  # Exit the loop when i equals 5
    print(i)  # 0, 1, 2, 3, 4

# Example 7: Loop with continue (skip current iteration)
print("\n=== for loop with continue ===")
for i in range(5):
    if i == 2:
        continue  # Skip when i equals 2, go to next iteration
    print(i)  # 0, 1, 3, 4

# Example 8: Loop with else (runs if loop completes normally)
print("\n=== for loop with else ===")
for i in range(3):
    print(i)
else:
    print("Loop completed!")  # This runs after the loop finishes

# =============================
# 2. WHILE LOOPS
# =============================
# A while loop continues as long as a condition is True

# Example 1: Simple while loop
print("\n=== simple while loop ===")
count = 0
while count < 5:
    print(count)
    count += 1  # Increment count

# Example 2: While loop with user input
print("\n=== while loop with condition ===")
num = 1
while num <= 5:
    print(f"Number: {num}")
    num += 1

# Example 3: While loop with break
print("\n=== while loop with break ===")
x = 0
while True:  # Infinite loop
    if x == 3:
        break  # Exit when x equals 3
    print(x)
    x += 1

# Example 4: While loop with continue
print("\n=== while loop with continue ===")
y = 0
while y < 5:
    y += 1
    if y == 3:
        continue  # Skip when y equals 3
    print(y)  # 1, 2, 4, 5

# Example 5: While loop with else
print("\n=== while loop with else ===")
z = 0
while z < 3:
    print(z)
    z += 1
else:
    print("While loop completed!")

# =============================
# 3. LOOP EXAMPLES - Practical Use Cases
# =============================

# Example 1: Sum numbers in a list
print("\n=== sum numbers using loop ===")
numbers = [1, 2, 3, 4, 5]
total = 0
for num in numbers:
    total += num
print(f"Sum: {total}")  # 15

# Example 2: Find maximum number
print("\n=== find max number ===")
numbers = [10, 25, 15, 30, 5]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"Maximum: {max_num}")  # 30

# Example 3: Print multiplication table
print("\n=== multiplication table ===")
for i in range(1, 6):
    for j in range(1, 6):
        print(f"{i}*{j}={i*j}", end=" ")
    print()  # New line after each row

# Example 4: Count occurrences of a character
print("\n=== count character in string ===")
text = "hello world"
char = "l"
count = 0
for c in text:
    if c == char:
        count += 1
print(f"'{char}' appears {count} times")  # 3

# Example 5: Create a list of squares
print("\n=== square numbers ===")
squares = []
for i in range(1, 6):
    squares.append(i**2)
print(squares)  # [1, 4, 9, 16, 25]

# =============================
# 4. KEY DIFFERENCES: for vs while
# =============================
# for loop: Use when you know how many iterations you need
# while loop: Use when the number of iterations depends on a condition

# for loop example:
for i in range(3):
    print(i)

# Equivalent while loop:
i = 0
while i < 3:
    print(i)
    i += 1

print("\n=== All loop examples completed ===")
