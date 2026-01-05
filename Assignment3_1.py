def factorial(number):
    """
    Calculates the factorial of a given number using recursion.

    Args:
        number: The non-negative integer for which to calculate the factorial.

    Returns:
        The factorial of the number.
    """
    if not isinstance(number, int) or number < 0:
        raise ValueError("Input must be a non-negative integer.")

    if number == 0:
        return 1
    else:
        return number * factorial(number - 1)

num=int(input("Enter a number: "))
# Call the function and print the output
result = factorial(num)
print(f"Factorial of {num} is: {result}")