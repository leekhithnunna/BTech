#include <stdio.h>
#include <stdlib.h>

// Node structure
struct Node {
    int data;
    struct Node* next;
};

void LL_create(struct Node** head, int n);
void LL_InsNode(struct Node** head, int New, int loc);
int LL_DelNode(struct Node** head, int key);
int* LL_search(struct Node* head, int key);
void displayLL(struct Node* head);

int main() {
    struct Node* head = NULL;
    int choice, n, New, loc, key;
    int* found;

    while (1) {
        printf("\nLinked List Menu\n");
        printf("1. Create LL of N nodes\n");
        printf("2. Insert a node to the LL\n");
        printf("3. Delete a node from the LL\n");
        printf("4. Search\n");
        printf("5. Display the LL\n");
        printf("6. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("Enter the number of nodes: ");
                scanf("%d", &n);
                LL_create(&head, n);
                break;
            case 2:
                printf("Enter new node value: ");
                scanf("%d", &New);
                printf("Enter location (1. Beginning, 2. Middle, 3. End): ");
                scanf("%d", &loc);
                LL_InsNode(&head, New, loc);
                break;
            case 3:
                printf("Enter the value of the node to be deleted: ");
                scanf("%d", &key);
                if (LL_DelNode(&head, key))
                    printf("Node with value %d deleted successfully.\n", key);
                else
                    printf("Node with value %d not found.\n", key);
                break;
            case 4:
                printf("Enter the value to search: ");
                scanf("%d", &key);
                found = LL_search(head, key);
                if (found)
                    printf("Node with value %d found.\n", *found);
                else
                    printf("Node with value %d not found.\n", key);
                break;
            case 5:
                displayLL(head);
                break;
            case 6:
                return 0;
            default:
                printf("Invalid choice. Please try again.\n");
        }
    }
    return 0;
}

void LL_create(struct Node** head, int n) {
    struct Node *newNode, *temp;
    int data, i;

    *head = (struct Node*)malloc(sizeof(struct Node));
    if (*head == NULL) {
        printf("Unable to allocate memory. Exiting...\n");
        exit(0);
    }

    printf("Enter the data of node 1: ");
    scanf("%d", &data);

    (*head)->data = data;
    (*head)->next = NULL;
    temp = *head;

    for (i = 2; i <= n; i++) {
        newNode = (struct Node*)malloc(sizeof(struct Node));
        if (newNode == NULL) {
            printf("Unable to allocate memory. Exiting...\n");
            exit(0);
        }

        printf("Enter the data of node %d: ", i);
        scanf("%d", &data);

        newNode->data = data;
        newNode->next = NULL;

        temp->next = newNode;
        temp = temp->next;
    }
}

void LL_InsNode(struct Node** head, int New, int loc) {
    struct Node *newNode, *temp, *prev;
    int key, midPoint, counter = 0;
    newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = New;
    newNode->next = NULL;

    if (loc == 1) { 
        newNode->next = *head;
        *head = newNode;
    } else if (loc == 3) { 
        if (*head == NULL) {
            *head = newNode;
        } else {
            temp = *head;
            while (temp->next != NULL) {
                temp = temp->next;
            }
            temp->next = newNode;
        }
    } else if (loc == 2) { 
        printf("Enter the value after which to insert the new node: ");
        scanf("%d", &key);
        temp = *head;
        while (temp != NULL && temp->data != key) {
            temp = temp->next;
        }
        if (temp != NULL) {
            newNode->next = temp->next;
            temp->next = newNode;
        } else {
            printf("Key not found.\n");
        }
    }
}

int LL_DelNode(struct Node** head, int key) {
    struct Node *temp, *prev;
    temp = *head;

    if (temp != NULL && temp->data == key) {
        *head = temp->next;
        free(temp);
        return 1;
    }

    while (temp != NULL && temp->data != key) {
        prev = temp;
        temp = temp->next;
    }

    if (temp == NULL) return 0;

    prev->next = temp->next;
    free(temp);
    return 1;
}

int* LL_search(struct Node* head, int key) {
    while (head != NULL) {
        if (head->data == key) {
            return &head->data;
        }
        head = head->next;
    }
    return NULL;
}

void displayLL(struct Node* head) {
    struct Node* temp = head;

    if (head == NULL) {
        printf("List is empty.\n");
        return;
    }

    while (temp != NULL) {
        printf("%d -> ", temp->data);
        temp = temp->next;
    }
    printf("NULL\n");
}
