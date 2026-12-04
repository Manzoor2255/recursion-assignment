def gcd(a, b):
    if a < 0 or b < 0:
        print("Please enter non-negative integers only.")
        return None
    if a == 0 and b == 0:
        print("GCD of 0 and 0 is undefined.")
    # Base case
    if b == 0:
        return a
    # Recursive case
    return gcd(b, a % b)


# Test Case 1: User input
num1 = int(input("Enter first non-negative integer: "))
num2 = int(input("Enter second non-negative integer: "))
print(f"The GCD of {num1} and {num2} is: {gcd(num1, num2)}")

# Test Case 2: Boundary case (one number is 0)
print(f"Boundary test GCD(0, 15): {gcd(0, 15)}")