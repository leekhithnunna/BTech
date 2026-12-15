#include <stdio.h>
#include <stdlib.h>
struct Node {
    int data;
    struct Node* next;
};
void insertAtEnd(struct Node** head_ref, int new_data) {
    struct Node* new_node = (struct Node*)malloc(sizeof(struct Node));
    struct Node* last = *head_ref;
    new_node->data = new_data;
    new_node->next = NULL;
    if (*head_ref == NULL) {
        *head_ref = new_node;
        return;
    }
    while (last->next != NULL) {
        last = last->next;
    }
    last->next = new_node;
}
void display(struct Node* head) {
    struct Node* temp = head;
    while (temp != NULL) {
        printf("%d ", temp->data);
        temp = temp->next;
    }
    printf("\n");
}
struct Node* mergeLists(struct Node* head1, struct Node* head2) {
    struct Node* mergedList = NULL;
    struct Node* tail = NULL;

    while (head1 != NULL && head2 != NULL) {
        if (head1->data <= head2->data) {
            if (mergedList == NULL) {
                mergedList = tail = head1;
            } else {
                tail->next = head1;
                tail = tail->next;
            }
            head1 = head1->next;
        } else {
            if (mergedList == NULL) {
                mergedList = tail = head2;
            } else {
                tail->next = head2;
                tail = tail->next;
            }
            head2 = head2->next;
        }
    }

    if (head1 != NULL)
        tail->next = head1;
    if (head2 != NULL)
        tail->next = head2;

    return mergedList;
}
void sortList(struct Node* head) {
    struct Node *ptr1, *ptr2;
    int temp;
    if (head == NULL)
        return;
    for (ptr1 = head; ptr1->next != NULL; ptr1 = ptr1->next) {
        for (ptr2 = ptr1->next; ptr2 != NULL; ptr2 = ptr2->next) {
            if (ptr1->data > ptr2->data) {
                temp = ptr1->data;
                ptr1->data = ptr2->data;
                ptr2->data = temp;
            }
        }
    }
}

int main() {
    struct Node* list1 = NULL;
    struct Node* list2 = NULL;
    struct Node* mergedList = NULL;
    int choice, data;

    printf("enter elements in first linked list (enter -1 to stop):\n");
    while (1) {
        scanf("%d", &data);
        if (data == -1)
            break;
        insertAtEnd(&list1, data);
    }

    printf("enter elements in the second linked list (enter -1 to stop):\n");
    while (1) {
        scanf("%d", &data);
        if (data == -1)
            break;
        insertAtEnd(&list2, data);
    }

    printf("Select your choise:\n");
    printf("1. Merge two linked lists\n");
    printf("2. Sort a linked list\n");
    printf("3. Merge two sorted linked lists\n");
    printf("Enter your choice: ");
    scanf("%d", &choice);

    switch (choice) {
        case 1:
            printf("Merged list= ");
            mergedList = mergeLists(list1, list2);
            display(mergedList);
            break;
        case 2:
            printf("Sorted list= ");
            sortList(list1);
            display(list1);
            break;
        case 3:
            printf("Merged sorted list= ");
            sortList(list1);
            sortList(list2);
            mergedList = mergeLists(list1, list2);
            display(mergedList);
            break;
        default:
            printf("Invalid choice\n");
            break;
    }
    return 0;
}