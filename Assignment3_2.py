import math

# 1. Ask the user for a number as input.
num_str = input("Enter a number: ")
num = float(num_str)

# 2. Use the math module to calculate the:
# o Square root of the number
square_root = math.sqrt(num)
# o Natural logarithm (log base e) of the number
natural_log = math.log(num)
# o Sine of the number (in radians)
sine_value = math.sin(num)

# 3. Display the calculated results.
print(f"The square root of {num} is: {square_root}")
print(f"The natural logarithm (log base e) of {num} is: {natural_log}")
print(f"The sine of {num} (in radians) is: {sine_value}")