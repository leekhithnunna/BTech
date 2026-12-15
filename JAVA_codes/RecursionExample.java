public class RecursionExample {
    public static int factorial(int n) {
        if (n == 0 || n == 1)
            return 1;
        else
            return n * factorial(n - 1);
    }

    public static void main(String[] args) {
        int n = 5; //only up to 33
        System.out.println("Factorial of " + n + " is: " + factorial(n));
    }
}
