def product_of_digits(n):
    if n < 0:
        print("Please enter a non-negative integer.")
        return None
    # Base case
    if n < 10:
        return n
    # Recursive case
    return (n % 10) * product_of_digits(n // 10)


# Test Case 1: User input
x = int(input("Enter a number to find the product of its digits: "))
print(f"The product of the digits of {x} is: {product_of_digits(x)}")

# Test Case 2: Boundary case
print(f"Boundary test (n = 0): {product_of_digits(0)}")