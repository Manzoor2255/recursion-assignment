def binary_search(arr, target, low, high):
    # Base case
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    # Recursive case
    if target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    return binary_search(arr, target, mid + 1, high)


# Test Case 1: User input
sorted_list = list(map(int, input("Enter sorted numbers separated by space: ").split()))
key = int(input("Enter element to search: "))
print(f"Index of {key}: {binary_search(sorted_list, key, 0, len(sorted_list) - 1)}")

# Test Case 2: Boundary case (target absent)
print(f"Boundary test (99 in [1, 3, 5]): {binary_search([1, 3, 5], 99, 0, 2)}")