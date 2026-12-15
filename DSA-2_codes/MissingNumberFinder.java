public class MissingNumberFinder {
    public static int findMissingNumber(int[] A, int x, int y) {

        int expectedSum = (y * (y + 1)) / 2 - ((x - 1) * x) / 2;

        int actualSum = 0;
        for (int num : A) {
            actualSum += num;
        }

        return expectedSum - actualSum;
    }

    public static void main(String[] args) {
        int[] A = {12, 10, 13, 16, 14, 15};
        int x = 10;
        int y = 16;
        int missingNumber = findMissingNumber(A, x, y);
        System.out.println("The missing number is: " + missingNumber);
    }
}
