def find_max(arr):
    # Base case
    if len(arr) == 1:
        return arr[0]
    # Recursive case
    max_rest = find_max(arr[1:])
    return arr[0] if arr[0] > max_rest else max_rest


# Test Case 1: User input
nums = list(map(int, input("Enter numbers separated by space: ").split()))
print(f"The maximum element in {nums} is: {find_max(nums)}")

# Test Case 2: Boundary case (single-element list)
print(f"Boundary test ([42]): {find_max([42])}")