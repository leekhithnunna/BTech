# Binary Search helper function to find the insertion position of 'key' in the sorted array 'arr'
# This is used to maintain the increasing subsequence in O(log N) time
def binary_search(arr, key):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return low  # Position to insert 'key'

# Function to find the Longest Increasing Subsequence (LIS)
def find_lis(a):
    if len(a) == 0:
        return []  # Edge case: empty input

    tail_idx = []          # Stores indices of potential LIS elements
    prev = [-1] * len(a)   # Stores previous element indices to reconstruct the LIS path

    # Iterate through each element in the array
    for i in range(len(a)):
        # Extract the actual values from the tail indices
        tail_vals = [a[j] for j in tail_idx]

        # Find the position to insert the current element a[i] using binary search
        pos = binary_search(tail_vals, a[i])

        # If the position is at the end, append the index to tail
        if pos == len(tail_idx):
            tail_idx.append(i)
        else:
            # Replace the existing element with current index to keep the smallest possible value
            tail_idx[pos] = i

        # Update the previous index link to build the LIS sequence later
        if pos > 0:
            prev[i] = tail_idx[pos - 1]

    # Reconstruct the LIS by backtracking using 'prev'
    res = []
    k = tail_idx[-1]  # Start from the last element index in LIS
    while k != -1:
        res.append(a[k])
        k = prev[k]

    return res[::-1]  # Reverse the result to get correct order

# Sample input
arr = [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]

# Call the function and print the result
print("LIS:", find_lis(arr))
