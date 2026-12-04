def permutations(s, current=""):
    # Base case
    if len(s) == 0:
        print(current)
        return
    # Recursive case
    for i in range(len(s)):
        permutations(s[:i] + s[i + 1:], current + s[i])


# Test Case 1: User input
text = input("Enter a string: ")
print(f"Permutations of '{text}':")
permutations(text)

# Test Case 2: Boundary case (single character)
print("Boundary test ('a'):")
permutations("a")