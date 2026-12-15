#include <stdio.h>

void readArray(int arr[20], int n);
void printArray(int arr[20], int n);
void reverseArray(int arr[20], int n);
void mergeArrays(int arr1[20], int m, int arr2[20], int n, int result[]);
void bubbleSort(int arr[20], int n);
void selectionSort(int arr[20], int n);
void insertionSort(int arr[20], int sn);
int linearSearch(int arr[20], int n, int key);
int binarySearch(int arr[20], int n, int key);
void deleteElement(int arr[20], int n, int index);
void insertElement(int arr[20], int n, int element, int index);

int main() {
    int choice;
    int array1[20], array2[20], mergedArray[20], n = 0, m = 0, mergedSize;

    do {
        printf("\nMenu:\n");
        printf("1. Read an array\n");
        printf("2. Print an array\n");
        printf("3. Reverse an array\n");
        printf("4. Merge two arrays and sort\n");
        printf("5. Bubble Sort\n");
        printf("6. Selection Sort\n");
        printf("7. Insertion Sort\n");
        printf("8. Linear Search\n");
        printf("9. Binary Search\n");
        printf("10. Delete an element\n");
        printf("11. Insert an element\n");
        printf("0. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) 
        {
            case 1:
                printf("Enter the size of the array: ");
                scanf("%d", &n);
                readArray(array1, n);
                break;
            case 2:
                printArray(array1, n);
                break;
            case 3:
                reverseArray(array1, n);
                break;
            case 4:
                printf("Enter the size of the second array: ");
                scanf("%d", &m);
                readArray(array2, m);
                mergeArrays(array1, n, array2, m, mergedArray);
                mergedSize = n + m;
                printf("Merged and sorted array: ");
                printArray(mergedArray, mergedSize);
                break;
            case 5:
                bubbleSort(array1, n);
                printf("Array sorted using Bubble Sort: ");
                printArray(array1, n);
                break;
            case 6:
                selectionSort(array1, n);
                printf("Array sorted using Selection Sort: ");
                printArray(array1, n);
                break;
            case 7:
                insertionSort(array1,n);
                printf("Array sorted using Insertion Sort: ");
                printArray(array1, n);
                break;
            case 8:
                {
                    int key;
                    printf("Enter the element to search: ");
                    scanf("%d", &key);
                    int index = linearSearch(array1, n, key);
                    if (index != -1)
                        printf("Element found at index %d\n", index);
                    else
                        printf("Element not found\n");
                }
                break;
            case 9:
                {
                    int key;
                    printf("Enter the element to search: ");
                    scanf("%d", &key);
                    int index = binarySearch(array1, n, key);
                    if (index != -1)
                        printf("Element found at index %d\n", index);
                    else
                        printf("Element not found\n");
                }
                break;
            case 10:
                {
                    int index;
                    printf("Enter the index of the element to delete: ");
                    scanf("%d", &index);
                    deleteElement(array1, &n, index);
                    printf("Element deleted successfully \n");
                }
                break;
            case 11:
                {
                    int element, index;
                    printf("Enter the element to insert: ");
                    scanf("%d", &element);
                    printf("Enter the index where to insert: ");
                    scanf("%d", &index);
                    insertElement(array1, &n, element, index);
                    printf("Element inserted successfully \n");
                }
                break;
            case 0:
                printf("Exiting...\n");
                break;
            default:
                printf("Invalid choice, Please enter a number between 0 and 11 \n");
        }
    } while(choice != 0);

    return 0;
}

void readArray(int arr[], int size) 
{
    printf("Enter %d elements:\n", size);
    for (int i = 0; i < size; i++) 
    {
        scanf("%d", &arr[i]);
    }
}

void printArray(int arr[], int size) 
{
    printf("Array: ");
    for (int i = 0; i < size; i++) 
    {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

void reverseArray(int arr[], int size) 
{
    printf("Reversed array: ");
    for (int i = size - 1; i >= 0; i--) 
    {
        printf("%d ", arr[i]);
    }
    printf("\n");
}

void mergeArrays(int array1[], int n, int arr2[], int m, int result[]) 
{
    // Merged the arrays
    for (int i = 0; i < n; i++) 
    {
        result[i] = array1[i];
    }
    for (int i = 0; i < m; i++) 
    {
        result[n + i] = array1[i];
    }
    
    // merged array
    insertionSort(result, n + m);
}

void bubbleSort(int arr[], int size) 
{
    for (int i = 0; i < size - 1; i++) 
    {
        for (int j = 0; j < size - i - 1; j++) 
        {
            if (arr[j] > arr[j + 1]) 
            {
                // Swap arr[j] and arr[j+1]
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
}

void selectionSort(int arr[], int size) 
{
    for (int i = 0; i < size - 1; i++) 
    {
        int minIndex = i;
        for (int j = i + 1; j < size; j++) 
        {
            if (arr[j] < arr[minIndex]) 
            {
                minIndex = j;
            }
        }
        // Swap arr[i] and arr[minIndex]
        int temp = arr[i];
        arr[i] = arr[minIndex];
        arr[minIndex] = temp;
    }
}
void insertionSort(int arr[], int size) 
{
    for (int i = 1; i < size; i++) 
    {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) 
        {
            arr[j + 1] = arr[j];
            j = j - 1;
        }
        arr[j + 1] = key;
    }
}

int linearSearch(int arr[], int size, int key) 
{
    for (int i = 0; i < size; i++) 
    {
        if (arr[i] == key) 
        {
            return i;
        }
    }
    return -1;
}
int binarySearch(int arr[], int size, int key) 
{
    int low = 0, high = size - 1;
    while (low <= high) 
    {
        int mid = low + (high - low) / 2;
        if (arr[mid] == key) 
        {
            return mid;
        } else if (arr[mid] < key) 
        {
            low = mid + 1;
        } else {
            high = mid - 1;
        }
    }
    return -1;
}
void deleteElement(int arr[], int size, int index) 
{
    if (index < 0 || index >= size) 
    {
        printf("Invalid index \n");
        return;
    }
    for (int i = index; i < size - 1; i++) 
    {
        arr[i] = arr[i + 1];
    }
    (size)--;
}
void insertElement(int arr[], int size, int element, int index) 
{
    if (index < 0 || index > size) 
    {
        printf("Invalid index \n");
        return;
    }
    for (int i = size; i > index; i--) 
    {
        arr[i] = arr[i - 1];
    }
    arr[index] = element;
    (size)++;
}