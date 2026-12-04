def reverse_number(n, rev=0):
    if n < 0:
        print("Please enter a non-negative integer.")
        return None
    if n == 0:
        return rev
    return reverse_number(n // 10, rev * 10 + (n % 10))


# Test Case 1: User input
x = int(input("Enter a non-negative integer to reverse: "))
print(f"The reverse of {x} is: {reverse_number(x)}")

# Test Case 2: Boundary case (n = 0)
print(f"Boundary test (0): {reverse_number(0)}")