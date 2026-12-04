def count_digits(n):
    if n < 0:
        n = -n
    # Base case
    if n < 10:
        return 1
    # Recursive case
    return 1 + count_digits(n // 10)


# Test Case 1: User input
x = int(input("Enter an integer to count its digits: "))
print(f"Number of digits in {x} is: {count_digits(x)}")

# Test Case 2: Boundary case (n = 0)
print(f"Boundary test (0): {count_digits(0)}")