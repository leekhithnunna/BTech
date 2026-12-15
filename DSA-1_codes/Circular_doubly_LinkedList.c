#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int data;
    struct Node* next;
    struct Node* prev;
} Node;

Node* createNode(int data) {
    Node* newNode = (Node*)malloc(sizeof(Node));
    if (!newNode) {
        printf("Memory Error\n");
        return NULL;
    }
    newNode->data = data;
    newNode->next = newNode;
    newNode->prev = newNode;
    return newNode;
}

Node* addNode(Node* head, int data) {
    Node* newNode = createNode(data);
    if (!newNode) return head;
    if (head == NULL) return newNode;
    newNode->next = head;
    newNode->prev = head->prev;
    head->prev->next = newNode;
    head->prev = newNode;
    return newNode;
}

Node* deleteNode(Node* head, Node* del) {
    if (head == NULL || del == NULL) return head;
    if (head == del) {
        if (head->next == head) {
            free(head);
            return NULL;
        }
        head = head->next;
        head->prev = head;
        free(del);
        return head;
    }
    del->prev->next = del->next;
    del->next->prev = del->prev;
    free(del);
    return head;
}

void displayList(Node* head) {
    if (head == NULL) {
        printf("List is empty\n");
        return;
    }
    Node* temp = head;
    do {
        printf("%d -> ", temp->data);
        temp = temp->next;
    } while (temp != head);
    printf("\n");
}

int isEmpty(Node* head) {
    return head == NULL;
}

int main() {
    Node* head = NULL;
    int size, i, data;
    printf("Enter the size of array: ");
    scanf("%d", &size);
    printf("Enter the elements in array: ");
    for (i = 0; i < size; i++) {
        scanf("%d", &data);
        head = addNode(head, data);
    }
    displayList(head);
    printf("Enter the element to delete: ");
    scanf("%d", &data);
    head = deleteNode(head, head->data == data ? head : head->prev);
    displayList(head);
    return 0;
}