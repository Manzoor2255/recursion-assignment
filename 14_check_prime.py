def is_prime(n, i=2):
    if n <= 1:
        print("Please enter an integer greater than 1.")
        return None
    # Base case
    if i * i > n:
        return True
    if n % i == 0:
        return False
    # Recursive case
    return is_prime(n, i + 1)


# Test Case 1: User input
num = int(input("Enter an integer greater than 1: "))
print(f"Is {num} prime? {is_prime(num)}")

# Test Case 2: Boundary case (smallest prime, n = 2)
print(f"Boundary test (2): {is_prime(2)}")