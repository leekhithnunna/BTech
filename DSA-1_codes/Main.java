import java.util.Scanner;

class Stack {
    int s[];
    int top;
    int Max;

    Stack(int m) {
        s = new int[m];
        top = -1;
        Max = m;
    }

    void push(int e) {
        if (top == Max - 1)
            System.out.println("Stack is full");
        else {
            top++;
            s[top] = e;
        }
    }

    int pop() {
        if (top == -1) {
            System.out.println("No elements to delete");
            return -1;
        } else {
            int temp = s[top];
            top--;
            return temp;
        }
    }

    boolean isEmpty() {
        return (top == -1);
    }

    int peek() {
        if (isEmpty()) {
            System.out.println("Stack is empty");
            return -1;
        } else {
            return s[top];
        }
    }

    void display() {
        if (isEmpty()) {
            System.out.println("Stack is empty");
        } else {
            System.out.print("Stack elements: ");
            for (int i = 0; i <= top; i++) {
                System.out.print(s[i] + " ");
            }
            System.out.println();
        }
    }
}

public class Main {
    public static void main(String args[]) {
        Scanner sc = new Scanner(System.in);

        // Ask user for the size of the stack
        System.out.print("Enter the size of the stack: ");
        int size = sc.nextInt();

        // Create a new stack with the given size
        Stack stk = new Stack(size);

        // Ask user to enter elements for the stack
        System.out.println("Enter " + size + " elements to push onto the stack:");
        for (int i = 0; i < size; i++) {
            int element = sc.nextInt();
            stk.push(element);
        }

        int choice = 0;
        while (choice != 5) {
            System.out.println("1. Push 2. Pop 3. Display 4. Peek 5. Stop");
            System.out.print("Enter your choice: ");
            choice = sc.nextInt();
            switch (choice) {
                case 1:
                    System.out.print("Enter the element to be pushed: ");
                    int element = sc.nextInt();
                    stk.push(element);
                    break;
                case 2:
                    System.out.println("The deleted element is: " + stk.pop());
                    break;
                case 3:
                    stk.display();
                    break;
                case 4:
                    int peekElement = stk.peek();
                    if (peekElement != -1)
                        System.out.println("Top element of the stack is: " + peekElement);
                    break;
                case 5:
                    System.out.println("Exiting program.");
                    break;
                default:
                    System.out.println("Invalid choice.");
            }
        }
        sc.close();
    }
}
