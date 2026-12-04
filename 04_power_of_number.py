def power(a, b):
    if a == 0 and b < 0:
        print("0 cannot be raised to a negative power.")
        return None
    # Base case
    if b == 0:
        return 1
    # Recursive case
    if b < 0:
        return 1 / power(a, -b)
    return a * power(a, b - 1)

# Test Case 1: User input
base = int(input("Enter the base number: "))
exp = int(input("Enter an exponent: "))
print(f"{base} raised to the power {exp} is: {power(base, exp)}")

# Test Case 2: Boundary case 
print(f"Boundary test (7^0): {power(7, 0)}")