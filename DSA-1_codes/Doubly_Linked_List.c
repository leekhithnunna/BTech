#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int data;
    struct Node* prev;
    struct Node* next;
} Node;

Node* createDLL(int n);
void displayDLL(Node* head);
void insertNode(Node** head, int data, int position);
Node* searchNode(Node* head, int key);
int getLength(Node* head);

int main() {
    Node* head = NULL;
    int choice, n, data, position, key;
    Node* foundNode = NULL;

    while (1) {
        printf("\nDoubly Linked List Operations\n");
        printf("1. Create DLL with N nodes\n");
        printf("2. Display the DLL\n");
        printf("3. Insert a new node\n");
        printf("4. Search for an element\n");
        printf("5. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("enter the number of nodes: ");
                scanf("%d", &n);
                head = createDLL(n);
                break;
            case 2:
                displayDLL(head);
                break;
            case 3:
                printf("enter the data for the new node: ");
                scanf("%d", &data);
                printf("Insert at (1= Beginning, 2= Middle, 3= End): ");
                scanf("%d", &position);
                insertNode(&head, data, position);
                break;
            case 4:
                printf("enter the element to search: ");
                scanf("%d", &key);
                foundNode = searchNode(head, key);
                if (foundNode != NULL) {
                    printf("element %d found in the list.\n", key);
                } else {
                    printf("Element %d not found in the list.\n", key);
                }
                break;
            case 5:
                printf("Exiting program.\n");
                return 0;
            default:
                printf("Invalid choice, Please try again.\n");
        }
    }

    return 0;
}

Node* createDLL(int n) {
    Node* head = NULL;
    Node* temp = NULL;
    Node* newNode = NULL;

    for (int i = 0; i < n; i++) {
        newNode = (Node*)malloc(sizeof(Node));
        printf("enter data for node %d: ", i + 1);
        scanf("%d", &newNode->data);
        newNode->prev = NULL;
        newNode->next = NULL;

        if (head == NULL) {
            head = newNode;
        } else {
            temp->next = newNode;
            newNode->prev = temp;
        }
        temp = newNode;
    }

    return head;
}

void displayDLL(Node* head) {
    Node* temp = head;
    printf("Doubly Linked List: ");
    while (temp != NULL) {
        printf("%d ", temp->data);
        temp = temp->next;
    }
    printf("\n");
}

void insertNode(Node** head, int data, int position) {
    Node* newNode = (Node*)malloc(sizeof(Node));
    newNode->data = data;
    newNode->prev = NULL;
    newNode->next = NULL;

    if (*head == NULL) { 
        *head = newNode;
    } else if (position == 1) { 
        newNode->next = *head;
        (*head)->prev = newNode;
        *head = newNode;
    } else if (position == 3) { 
        Node* temp = *head;
        while (temp->next != NULL) {
            temp = temp->next;
        }
        temp->next = newNode;
        newNode->prev = temp;
    } else { 
        Node* temp = *head;
        int len = getLength(*head);
        int mid = (len % 2 == 0) ? (len / 2) : (len / 2 + 1);
        for (int i = 1; i < mid && temp != NULL; i++) {
            temp = temp->next;
        }
        if (temp != NULL) {
            newNode->next = temp->next;
            newNode->prev = temp;
            if (temp->next != NULL) {
                temp->next->prev = newNode;
            }
            temp->next = newNode;
        }
    }
}

Node* searchNode(Node* head, int key) {
    Node* temp = head;
    while (temp != NULL) {
        if (temp->data == key) {
            return temp;
        }
        temp = temp->next;
    }
    return NULL;
}

int getLength(Node* head) {
    int len = 0;
    Node* current = head;
    while (current != NULL) {
        len++;
        current = current->next;
    }
    return len;
}