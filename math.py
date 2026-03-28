import math
# print(dir(math))

print(f"{math.pi:.2f}")

['__doc__', '__loader__', '__name__', '__package__', '__spec__', 'acos', 'acosh', 'asin', 'asinh', 'atan', 'atan2', 'atanh', 'cbrt', 'ceil', 'comb', 'copysign', 'cos', 'cosh', 'degrees', 'dist', 'e', 'erf', 'erfc', 'exp', 'exp2', 'expm1', 'fabs', 'factorial', 'floor', 'fma', 'fmod', 'frexp', 'fsum', 'gamma', 'gcd', 'hypot', 'inf', 'isclose', 'isfinite', 'isinf', 'isnan', 'isqrt', 'lcm', 'ldexp', 'lgamma', 'log', 'log10', 'log1p', 'log2', 'modf', 'nan', 'nextafter', 'perm', 'pi', 'pow', 'prod', 'radians', 'remainder', 'sin', 'sinh', 'sqrt', 'sumprod', 'tan', 'tanh', 'tau', 'trunc', 'ulp']


import math

# === Math module constants ===
print(math.pi)      # pi: 3.141592653589793
print(math.e)       # Euler's number: 2.718281828459045
print(math.tau)     # tau (2*pi): 6.283185307179586
print(math.inf)     # Infinity
print(math.nan)     # Not a Number

# === Trigonometric functions ===
print(math.sin(math.pi/2))   # Sine of 90 degrees (1.0)
print(math.cos(0))           # Cosine of 0 degrees (1.0)
print(math.tan(math.pi/4))   # Tangent of 45 degrees (1.0)
print(math.degrees(math.pi)) # Convert radians to degrees (180.0)
print(math.radians(180))     # Convert degrees to radians (3.141592653589793)

# === Inverse trigonometric functions ===
print(math.asin(1))          # arcsin(1) = pi/2
print(math.acos(1))          # arccos(1) = 0
print(math.atan(1))          # arctan(1) = pi/4

# === Exponential and logarithmic functions ===
print(math.exp(2))           # e^2
print(math.log(10))          # Natural log of 10
print(math.log10(100))       # Log base 10 of 100
print(math.log2(8))          # Log base 2 of 8

# === Power and roots ===
print(math.pow(2, 3))        # 2^3 = 8.0
print(math.sqrt(16))         # Square root of 16 = 4.0

# === Rounding and remainder ===
print(math.ceil(2.3))        # 3
print(math.floor(2.7))       # 2
print(math.trunc(2.7))       # 2
print(math.fmod(7, 3))       # 1.0

# === Factorial and combinatorics ===
print(math.factorial(5))     # 120
print(math.comb(5, 2))       # 10 (combinations)
print(math.perm(5, 2))       # 20 (permutations)

# === GCD and LCM ===
print(math.gcd(12, 18))      # 6
print(math.lcm(12, 18))      # 36

# === Special functions ===
print(math.isclose(0.1+0.2, 0.3))  # True
print(math.isfinite(10))           # True
print(math.isnan(math.nan))        # True
print(math.isinf(math.inf))        # True

# === Other useful functions ===
print(math.copysign(1, -5))        # 1.0 with the sign of -5 (-1.0)
print(math.fabs(-7))               # Absolute value (7.0)
print(math.hypot(3, 4))            # sqrt(3^2 + 4^2) = 5.0

# For a full list, use: print(dir(math))