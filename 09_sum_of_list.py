def list_sum(arr):
    # Base case
    if len(arr) == 0:
        return 0
    # Recursive case
    return arr[0] + list_sum(arr[1:])


# Test Case 1: User input
nums = list(map(int, input("Enter numbers separated by space: ").split()))
print(f"The sum of {nums} is: {list_sum(nums)}")

# Test Case 2: Boundary case (empty list)
print(f"Boundary test ([]): {list_sum([])}")