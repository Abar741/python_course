import math

# Take diameter as input
diameter = float(input("Enter the diameter of the circle: "))

# Calculate radius
radius = diameter / 2

# Calculate area using formula: A = π * r²
area = math.pi * radius ** 2

print(f"Diameter: {diameter}")
print(f"Radius: {radius}")
print(f"Area of the circle: {area:.2f}")

# Take diameter as input
diameter = float(input("Enter the diameter of the circle: "))

# Calculate radius and area
radius = diameter / 2
area = 3.14159 * radius ** 2

print(f"Area of the circle: {area:.2f}")