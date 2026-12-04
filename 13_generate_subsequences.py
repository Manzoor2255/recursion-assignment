def subsequences(s, current=""):
    # Base case
    if len(s) == 0:
        print(current)
        return
    # Recursive case
    subsequences(s[1:], current + s[0]) 
    subsequences(s[1:], current)        


# Test Case 1: User input
text = input("Enter a string: ")
print(f"Subsequences of '{text}':")
subsequences(text)

# Test Case 2: Boundary case (empty string)
print("Boundary test (''):")
subsequences("")