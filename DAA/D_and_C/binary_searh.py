def binary_search(arr, low, high, target):
    if low > high:
        return -1  # Target not found

    mid = (low + high) // 2  # Find the middle index

    if arr[mid] == target:
        return mid  # Target found at index mid
    elif arr[mid] > target:
        return binary_search(arr, low, mid - 1, target)  # Search in the left half
    else:
        return binary_search(arr, mid + 1, high, target)  # Search in the right half

# Example usage
arr = [2, 3, 4, 10, 15, 20, 30]
target = 10

index = binary_search(arr, 0, len(arr) - 1, target)
if index != -1:
    print(f"Element {target} found at index {index}")
else:
    print(f"Element {target} not found")
