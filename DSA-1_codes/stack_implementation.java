import java.util.Scanner;

public class stack_implementation {
    private static final int MAX_SIZE = 100;
    private static int[] stack = new int[MAX_SIZE];
    private static int top = -1;

    private static void push(int element) {
        if (top == MAX_SIZE - 1) {
            System.out.println("Stack is Overflow, Cannot push more elements.");
        } else {
            top++;
            stack[top] = element;
            System.out.println("Element " + element + " pushed to stack.");
        }
    }

    private static int pop() {
        if (top == -1) {
            System.out.println("Stack is Underflow, no elements to pop.");
            return -1;
        } else {
            int poppedElement = stack[top];
            top--;
            System.out.println("Element " + poppedElement + " popped from stack.");
            return poppedElement;
        }
    }

    private static void display() {
        if (top == -1) {
            System.out.println("Stack is empty.");
        } else {
            System.out.print("Elements in stack: ");
            for (int i = 0; i <= top; i++) {
                System.out.print(stack[i] + " ");
            }
            System.out.println();
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Enter the number of elements in the stack: ");
        int n = scanner.nextInt();

        System.out.println("Enter " + n + " elements in the stack:");
        for (int i = 0; i < n; i++) {
            stack[++top] = scanner.nextInt();
        }

        int choice;
        do {
            System.out.println("\nStack Operations");
            System.out.println("1. Push");
            System.out.println("2. Pop");
            System.out.println("3. Display");
            System.out.println("4. Exit");
            System.out.print("Enter your choice: ");
            choice = scanner.nextInt();

            switch (choice) {
                case 1:
                    System.out.print("Enter element to push: ");
                    int element = scanner.nextInt();
                    push(element);
                    break;
                case 2:
                    pop();
                    break;
                case 3:
                    display();
                    break;
                case 4:
                    System.out.println("Exiting program.");
                    break;
                default:
                    System.out.println("Invalid choice.");
            }
        } while (choice != 4);

        scanner.close();
    }
}
