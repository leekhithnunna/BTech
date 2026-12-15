import java.util.Scanner;

public class queue {
    private static final int MAX_SIZE = 100;
    private static int[] queue = new int[MAX_SIZE];
    private static int front = -1;
    private static int rear = -1;

    private static void enqueue(int element) {
        if (rear == MAX_SIZE - 1) {
            System.out.println("Queue is Overflow, Cannot enqueue more elements.");
        } else {
            if (front == -1) {
                front = 0;
            }
            queue[++rear] = element;
        }
    }

    private static int dequeue() {
        if (front == -1 || front > rear) {
            System.out.println("Queue is Underflow, no elements to dequeue.");
            return -1;
        } else {
            int dequeuedElement = queue[front++];
            System.out.println("Element " + dequeuedElement + " dequeued from the queue.");
            if (front > rear) {
                front = rear = -1;
            }
            return dequeuedElement;
        }
    }

    private static void display() {
        if (front == -1 || front > rear) {
            System.out.println("Queue is empty.");
        } else {
            System.out.print("Elements in queue: ");
            for (int i = front; i <= rear; i++) {
                System.out.print(queue[i] + " ");
            }
            System.out.println();
        }
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print("Enter the number of elements to enqueue: ");
        int n = scanner.nextInt();

        System.out.println("Enter " + n + " elements to enqueue:");
        for (int i = 0; i < n; i++) {
            int element = scanner.nextInt();
            enqueue(element);
        }
        int choice;
        do {
            System.out.println("\nQueue Operations");
            System.out.println("1. Enqueue");
            System.out.println("2. Dequeue");
            System.out.println("3. Display");
            System.out.println("4. Exit");
            System.out.print("Enter your choice: ");
            choice = scanner.nextInt();

            switch (choice) {
                case 1:
                    System.out.print("Enter element to enqueue: ");
                    int element = scanner.nextInt();
                    enqueue(element);
                    break;
                case 2:
                    dequeue();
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
