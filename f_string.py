# ============================================
# F-STRING PRACTICE: FORMATTED STRINGS
# ============================================

print("=" * 50)
print("F-STRING PRACTICE EXERCISES")
print("=" * 50)

# ============================================
# EXERCISE 1: Basic Variable Insertion
# ============================================
# PURPOSE: Insert variables directly into strings using f-strings
# WHERE TO USE: User profiles, greeting messages, personalized content, email templates
# WHY IMPORTANT: Makes code readable and cleaner than concatenation. Dynamic content generation.
# REAL-WORLD EXAMPLE: Chat applications, social media posts, personalized emails

print("\n1. BASIC VARIABLE INSERTION")
print("-" * 50)

name = "Abrar"
city = "Karachi"
age = 20

output = f"My name is {name}, I am from {city} and I am {age} years old"
print(output)


# ============================================
# EXERCISE 2: Mathematical Operations
# ============================================
# PURPOSE: Perform calculations inside f-strings without creating separate variables
# WHERE TO USE: Calculators, financial software, scientific applications, dashboards
# WHY IMPORTANT: Reduces code lines, improves performance, makes calculations inline
# REAL-WORLD EXAMPLE: Invoice systems, banking apps, grade calculators, statistical reports

print("\n2. MATHEMATICAL OPERATIONS")
print("-" * 50)

num1 = 15
num2 = 8

print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")


# ============================================
# EXERCISE 3: String Methods Inside F-String
# ============================================
# PURPOSE: Apply string methods (upper, lower, etc.) directly within f-strings
# WHERE TO USE: Data cleaning, text processing, report generation, logging systems
# WHY IMPORTANT: Transforms data during display without pre-processing. Saves memory and time.
# REAL-WORLD EXAMPLE: User profile displays (names in title case), database report generation

print("\n3. STRING METHODS INSIDE F-STRING")
print("-" * 50)

text = "hello world"
print(f"Original: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Capitalized: {text.capitalize()}")
print(f"Title case: {text.title()}")
print(f"Length: {len(text)}")
print(f"Reversed: {text[::-1]}")


# ============================================
# EXERCISE 4: Decimal Precision (Important!)
# ============================================
# PURPOSE: Control number of decimal places displayed for currency, percentages, measurements
# WHERE TO USE: Banking systems, e-commerce, scientific calculations, medical reports
# WHY IMPORTANT: Prevents rounding errors in financial calculations. Legal requirement for money display.
# REAL-WORLD EXAMPLE: Price displays ($99.99), interest rates (3.5%), test scores (95.50%)
# FORMATS: :.2f (2 decimals), :.0f (no decimals), :.1f (1 decimal)

print("\n4. DECIMAL PRECISION")
print("-" * 50)

price = 1234.56789
percentage = 85.5555

print(f"Price (2 decimals): ${price:.2f}")
print(f"Price (no decimals): ${price:.0f}")
print(f"Price (3 decimals): ${price:.3f}")
print(f"Percentage: {percentage:.1f}%")


# ============================================
# EXERCISE 5: Number Formatting
# ============================================
# PURPOSE: Add comma separators to large numbers for readability
# WHERE TO USE: Financial reports, sales dashboards, inventory systems, statistical displays
# WHY IMPORTANT: Large numbers are hard to read (1000000 vs 1,000,000). Industry standard format.
# REAL-WORLD EXAMPLE: Salary displays ($1,50,000), population stats, transaction amounts
# FORMAT: :, (comma every 3 digits), :,.2f (comma with 2 decimals)

print("\n5. NUMBER FORMATTING")
print("-" * 50)

large_num = 1234567
print(f"Without comma: {large_num}")
print(f"With comma: {large_num:,}")
print(f"With comma and decimals: {large_num:,.2f}")


# ============================================
# EXERCISE 6: Scientific Notation
# ============================================
# PURPOSE: Display very large or very small numbers in scientific notation
# WHERE TO USE: Physics, astronomy, chemistry, engineering calculations, scientific research
# WHY IMPORTANT: Makes extremely large/small numbers compact and understandable (1.23e+03 = 1230)
# REAL-WORLD EXAMPLE: Planck's constant (6.62e-34), astronomical distances (4.24e+16 meters)
# FORMAT: :e (exponential), :.2e (exponential with 2 decimals)

print("\n6. SCIENTIFIC NOTATION")
print("-" * 50)

value = 1234.5678
print(f"Standard: {value}")
print(f"Scientific: {value:e}")
print(f"Scientific (2 decimals): {value:.2e}")


# ============================================
# EXERCISE 7: Padding and Alignment
# ============================================
# PURPOSE: Align text/numbers in columns with fixed width and padding
# WHERE TO USE: Database reports, CSV generation, table displays, log files, receipts
# WHY IMPORTANT: Creates professional-looking aligned output. Essential for CLI applications.
# REAL-WORLD EXAMPLE: Invoice tables, employee records, bank statements, console dashboards
# FORMATS: :<15 (left align, 15 chars), :>15 (right align, 15 chars), :^15 (center, 15 chars)
#          :05d (pad zeros, 5 digits total), :-^40 (center with dash padding)

print("\n7. PADDING AND ALIGNMENT")
print("-" * 50)

word = "Python"
print(f"Left align (15 chars):   '{word:<15}'")
print(f"Right align (15 chars):  '{word:>15}'")
print(f"Center align (15 chars): '{word:^15}'")

num = 42
print(f"\nNumber left align:   '{num:<10}'")
print(f"Number right align:  '{num:>10}'")
print(f"Number with zeros:   '{num:05d}'")


# ============================================
# EXERCISE 8: Practical Example - Invoice
# ============================================
# PURPOSE: Generate professional invoice output with calculated totals and taxes
# WHERE TO USE: E-commerce platforms, billing systems, accounting software, POS systems
# WHY IMPORTANT: Real-world application combining multiple formatting techniques (decimals, commas)
# REAL-WORLD EXAMPLE: Amazon order invoice, restaurant bill, medical invoice, freelance receipt
# DEMONSTRATES: Decimal precision (:.2f), large number formatting (:,), readability with formatting

print("\n8. PRACTICAL EXAMPLE - INVOICE")
print("-" * 50)

item_name = "Laptop"
unit_price = 85000.50
quantity = 2
total = unit_price * quantity
tax_rate = 0.17
tax = total * tax_rate
grand_total = total + tax

print(f"Item: {item_name}")
print(f"Unit Price: Rs. {unit_price:,.2f}")
print(f"Quantity: {quantity}")
print(f"Subtotal: Rs. {total:,.2f}")
print(f"Tax (17%): Rs. {tax:,.2f}")
print(f"Grand Total: Rs. {grand_total:,.2f}")


# ============================================
# EXERCISE 9: Creating a Table
# ============================================
# PURPOSE: Create aligned, professional-looking table output for data display
# WHERE TO USE: Data analysis reports, database viewers, data science outputs, admin dashboards
# WHY IMPORTANT: Makes raw data readable and organized. Industry standard for data presentation.
# REAL-WORLD EXAMPLE: Employee roster, inventory list, sales report, student grade sheet
# COMBINES: Alignment (:<, :>), padding, spacing, and iteration for rows

print("\n9. CREATING A TABLE WITH F-STRINGS")
print("-" * 50)

products = [
    ("Laptop", 85000, 2),
    ("Phone", 35000, 5),
    ("Tablet", 25000, 3),
]

print(f"{'Item':<15} {'Price':>12} {'Qty':>5} {'Total':>15}")
print("-" * 50)

for item, price, qty in products:
    total = price * qty
    print(f"{item:<15} Rs. {price:>10,.0f} {qty:>5} Rs. {total:>13,.0f}")


# ============================================
# EXERCISE 10: User Input with Formatting
# ============================================
# PURPOSE: Take user input and display it in professionally formatted output
# WHERE TO USE: Student management systems, assessment tools, data collection forms, surveys
# WHY IMPORTANT: Creates polished user experience even when working with user-provided data
# REAL-WORLD EXAMPLE: Exam result generation, registration confirmation, report cards
# DEMONSTRATES: Combining input(), calculations, alignment, and formatting all together

print("\n10. USER INPUT WITH FORMATTING")
print("-" * 50)

student_name = input("Enter student name: ")
student_id = input("Enter student ID: ")
marks = float(input("Enter marks obtained: "))
total_marks = 100

percentage = (marks / total_marks) * 100

print(f"\n{'Student Report':-^40}")
print(f"Name: {student_name:<30}")
print(f"ID: {student_id:<32}")
print(f"Marks: {marks:>35.0f}/{total_marks}")
print(f"Percentage: {percentage:>32.2f}%")


# ============================================
# EXERCISE 11: List/Dictionary with Formatting
# ============================================
# PURPOSE: Format data extracted from dictionaries/lists in f-strings
# WHERE TO USE: API response formatting, user profile displays, object data printing, logging
# WHY IMPORTANT: Bridges structured data with readable output. Common in REST APIs and databases.
# REAL-WORLD EXAMPLE: User profile card (from database), JSON API response display, config viewer
# DEMONSTRATES: Accessing dictionary values, formatting decimals, combining multiple data sources

print("\n11. LIST AND DICTIONARY FORMATTING")
print("-" * 50)

student = {
    "name": "Ali Khan",
    "age": 20,
    "gpa": 3.85,
    "city": "Lahore"
}

print(f"Name: {student['name']}")
print(f"Age: {student['age']}")
print(f"GPA: {student['gpa']:.2f}")
print(f"City: {student['city']}")


# ============================================
# EXERCISE 12: Complex Expressions
# ============================================
# PURPOSE: Use functions and complex logic inside f-strings for advanced calculations
# WHERE TO USE: Statistical reports, data analysis, mathematical applications, batch processing
# WHY IMPORTANT: Reduces code length. Allows inline statistics without helper variables.
# REAL-WORLD EXAMPLE: Average salary calculation, min/max temperatures in weather app, grade analysis
# DEMONSTRATES: Using min(), max(), sum(), mathematical operations all inside f-string

print("\n12. COMPLEX EXPRESSIONS IN F-STRINGS")
print("-" * 50)

a = 10
b = 20
c = 5

print(f"a = {a}, b = {b}, c = {c}")
print(f"Average = {(a + b + c) / 3:.2f}")
print(f"Maximum = {max(a, b, c)}")
print(f"Minimum = {min(a, b, c)}")


# ============================================
# EXERCISE 13: Boolean and Conditional
# ============================================
# PURPOSE: Use if-else logic inside f-strings to display conditional text
# WHERE TO USE: Status displays, eligibility checks, membership tiers, age verification
# WHY IMPORTANT: Creates dynamic output based on conditions. Replaces complex if-else for simple cases.
# REAL-WORLD EXAMPLE: Pass/Fail display, Adult/Minor status, Premium/Free user label
# FORMAT: f"{'Adult' if condition else 'Minor'}" - ternary operator in f-string

print("\n13. BOOLEAN AND CONDITIONAL FORMATTING")
print("-" * 50)

age = 25
is_adult = age >= 18

print(f"Age: {age}")
print(f"Is Adult: {is_adult}")
print(f"Status: {'Adult' if age >= 18 else 'Minor'}")


# ============================================
# EXERCISE 14: Escape Characters in F-String
# ============================================
# PURPOSE: Include special characters (quotes, backslashes) inside f-strings
# WHERE TO USE: File path displays, JSON formatting, command line output, error messages
# WHY IMPORTANT: Allows displaying strings with quotes and special characters without breaking syntax
# REAL-WORLD EXAMPLE: File path display (C:\Users\Name), quoted text in comments, JSON output
# ESCAPES: \" (double quote), \\ (backslash), \n (newline - but rarely in f-strings)

print("\n14. ESCAPE CHARACTERS IN F-STRINGS")
print("-" * 50)

name = "Ahmed"
print(f"Hello, {name}!")
print(f"He said: \"I love Python\"")
print(f"Path: C:\\Users\\{name}\\Documents")


# ============================================
# EXERCISE 15: Challenge - Store Receipt
# ============================================
# PURPOSE: Complete real-world project combining ALL formatting techniques for professional receipt
# WHERE TO USE: Point-of-Sale (POS) systems, e-commerce checkout, billing software, supermarkets
# WHY IMPORTANT: Demonstrates practical application of formatting in actual business systems
# REAL-WORLD EXAMPLE: Amazon receipt, restaurant bill, supermarket invoice, online order confirmation
# COMBINES: Tables, alignment, decimals, calculations, headers, footers, professional layout
# DEMONSTRATES: Every formatting technique learned: alignment, padding, decimals, commas, lines

print("\n15. CHALLENGE - STORE RECEIPT")
print("-" * 50)

store_name = "Tech Store"
date = "26/03/2026"
items = [("USB Cable", 500, 2), ("Mouse", 1500, 1), ("Keyboard", 3500, 1)]
discount_percent = 10

# Calculate totals
subtotal = sum(price * qty for _, price, qty in items)
discount = subtotal * (discount_percent / 100)
gst = (subtotal - discount) * 0.17
final_total = subtotal - discount + gst

print(f"\n{store_name:^50}")
print(f"Date: {date:>44}")
print("=" * 50)
print(f"{'Item':<20} {'Price':>12} {'Qty':>6} {'Total':>10}")
print("-" * 50)

for item, price, qty in items:
    total = price * qty
    print(f"{item:<20} Rs.{price:>10.0f} {qty:>6} Rs.{total:>8.0f}")

print("-" * 50)
print(f"{'Subtotal:':<38} Rs. {subtotal:>10,.2f}")
print(f"{'Discount (10%):':<38} Rs. {discount:>10,.2f}")
print(f"{'GST (17%):':<38} Rs. {gst:>10,.2f}")
print("=" * 50)
print(f"{'TOTAL:':<38} Rs. {final_total:>10,.2f}")
print("=" * 50)

print("\nThank you for shopping!")
