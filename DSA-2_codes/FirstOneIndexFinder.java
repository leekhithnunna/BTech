import java.util.Scanner;

public class FirstOneIndexFinder {
    public static int findFirstOne(int[] A) {
        int left = 0;
        int right = A.length - 1;

        while (left <= right) {
            int mid = left + (right - left) / 2;

            if (A[mid] == 1) {
                right = mid - 1; 
            } else {
                left = mid + 1; 
            }
        }

        return (left < A.length && A[left] == 1) ? left : -1;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Enter the size of the array: ");
        int size = scanner.nextInt();

        int[] A = new int[size];

        System.out.println("Enter the sorted array elements (only 0s and 1s):");
        for (int i = 0; i < size; i++) {
            A[i] = scanner.nextInt();
        }

        int index = findFirstOne(A);

        if (index != -1) {
            System.out.println("The first index of 1 is: " + index);
        } else {
            System.out.println("No 1s found in the array.");
        }

        scanner.close();
    }
}
