# Sum of first N natural numbers using recursion
def sum_natural(n):
    # Base case
    if n <= 1:
        return n
    # Recursive case
    return n + sum_natural(n - 1)


# Test Case 1: User input
x = int(input("Enter a number up to which you want to find the sum: "))
print(f"The sum of natural numbers up to {x} is: {sum_natural(x)}")

# Test Case 2: Boundary case
print(f"Boundary test (n = 1): {sum_natural(1)}")