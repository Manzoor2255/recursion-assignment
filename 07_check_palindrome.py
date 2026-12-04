def is_palindrome(s):
    # Base case
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    # Recursive case
    return is_palindrome(s[1:-1])


# Test Case 1: User input
text = input("Enter a string to check palindrome: ")
print(f"Is '{text}' a palindrome? {is_palindrome(text)}")

# Test Case 2: Boundary cases (empty string & case-sensitivity check)
print(f"Case-sensitivity test ('Racecar'): {is_palindrome('Racecar')}")