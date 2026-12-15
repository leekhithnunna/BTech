def merge_sort(arr):
    if len(arr) > 1:
        # Finding the middle of the array
        mid = len(arr) // 2

        # Dividing the array elements into two halves
        left = arr[:mid]
        right = arr[mid:]

        # Recursive call on each half
        merge_sort(left)
        merge_sort(right)

        # Merging the sorted halves
        i = j = k = 0

        # Copy data to temp arrays left[] and right[]
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1
            k += 1

        # Checking for any remaining elements in left[]
        while i < len(left):
            arr[k] = left[i]
            i += 1
            k += 1

        # Checking for any remaining elements in right[]
        while j < len(right):
            arr[k] = right[j]
            j += 1
            k += 1

def main():
    # Sample input
    arr = [12, 34, 2, 15, 7, 4, 9, 1, 8, 3, 6, 5, 11, 10]

    print("Original array:", arr)
    merge_sort(arr)
    print("Sorted array:", arr)

main()