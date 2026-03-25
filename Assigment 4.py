# Take temperature in Celsius as input
celsius = float(input("Enter temperature in Celsius: "))

# Convert to Fahrenheit using formula: F = (C × 9/5) + 32
fahrenheit = (celsius * 9/5) + 32

# Display the result
print(f"{celsius}°C = {fahrenheit}°F")