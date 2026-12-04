def sum_of_digits(n):
    if n < 0:
        n = -n
    # Base case
    if n < 10:
        return n
    # Recursive case
    return (n % 10) + sum_of_digits(n // 10)


# Test Case 1: User input
x = int(input("Enter an integer to find the sum of its digits: "))
print(f"The sum of the digits of {x} is: {sum_of_digits(x)}")

# Test Case 2: Boundary case
print(f"Boundary test (-409): {sum_of_digits(-409)}")