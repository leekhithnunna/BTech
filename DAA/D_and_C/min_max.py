def find_min_max(arr, left, right):
    # If the array has only one element
    if left == right:
        return arr[left], arr[left]

    # If the array has two elements, return min and max directly
    if right - left == 1:
        return (min(arr[left], arr[right]), max(arr[left], arr[right]))

    # Divide the array into two halves
    mid = (left + right) // 2
    min1, max1 = find_min_max(arr, left, mid)
    min2, max2 = find_min_max(arr, mid + 1, right)

    # Combine the results from two halves
    return min(min1, min2), max(max1, max2)

# Example usage:
arr = [3, 5, 1, 9, 2, 8, 77, 4]
min_val, max_val = find_min_max(arr, 0, len(arr) - 1)
print(f"Minimum: {min_val}, Maximum: {max_val}")
