import java.util.Scanner;

public class TicketingSystem {
    private static class Node {
        String name;
        Node next;

        Node(String name) {
            this.name = name;
            this.next = null;
        }
    }

    private Node front; 
    private Node rear;  
    private int totalTicketsIssued; 

    public TicketingSystem() {
        front = null;
        rear = null;
        totalTicketsIssued = 0;
    }

    public void RequestTicket(String userName) {
        Node newNode = new Node(userName);
        if (rear == null) {
            front = newNode;
            rear = newNode;
        } else {
            rear.next = newNode;
            rear = newNode;
        }
        totalTicketsIssued++; 
        System.out.println("Ticket requested by: " + userName);
    }

    public void RetrieveNext() {
        if (front != null) {
            System.out.println("Next ticket holder: " + front.name);
        } else {
            System.out.println("No tickets in the queue.");
        }
    }

    public void RemoveTicket() {
        if (front != null) {
            System.out.println("Ticket removed for: " + front.name);
            front = front.next; 
            if (front == null) {
                rear = null; 
            }
        } else {
            System.out.println("No tickets to remove.");
        }
    }

    public void GetTotalTicket() {
        System.out.println("Total tickets issued: " + totalTicketsIssued);
    }

    public static void main(String[] args) {
        TicketingSystem ticketingSystem = new TicketingSystem();
        Scanner scanner = new Scanner(System.in);

        while (true) {
            System.out.println("\nChoose an operation:");
            System.out.println("1. Request Ticket");
            System.out.println("2. Retrieve Next Ticket");
            System.out.println("3. Remove Ticket");
            System.out.println("4. Get Total Tickets Issued");
            System.out.println("5. Exit");

            int choice = scanner.nextInt();
            scanner.nextLine(); 

            switch (choice) {
                case 1:
                    System.out.print("Enter your name to request a ticket: ");
                    String name = scanner.nextLine();
                    ticketingSystem.RequestTicket(name);
                    break;
                case 2:
                    ticketingSystem.RetrieveNext();
                    break;
                case 3:
                    ticketingSystem.RemoveTicket();
                    break;
                case 4:
                    ticketingSystem.GetTotalTicket();
                    break;
                case 5:
                    System.out.println("Exiting the ticketing system.");
                    scanner.close();
                    return;
                default:
                    System.out.println("Invalid choice. Please enter a number between 1 and 5.");
            }
        }
    }
}
