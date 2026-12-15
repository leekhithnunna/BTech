#include <stdio.h>
#define MAX_SIZE 100

int stack[MAX_SIZE];
int top = -1;

void push(int element) {
    if (top == MAX_SIZE - 1) {
        printf("Stack is Overflow, Cannot push more elements.\n");
    } else {
        top++;
        stack[top] = element;
        printf("element %d pushed to stack.\n", element);
    }
}
int pop() {
    if (top == -1) {
        printf("Stack is Underflow, no elements to pop.\n");
        return -1;
    } else {
        int popped_element = stack[top];
        top--;
        printf("element %d popped from stack\n", popped_element);
        return popped_element;
    }
}

void display() {
    if (top == -1) {
        printf("Stack is empty\n");
    } else {
        printf("elements in stack: ");
        for (int i = 0; i <= top; i++) {
            printf("%d ", stack[i]);
        }
        printf("\n");
    }
}

int main() {
    int n, element;

    printf("Enter the no.of elements in the array= ");
    scanf("%d", &n);

    printf("enter %d elements in array=\n", n);
    for (int i = 0; i < n; i++) {
        scanf("%d", &stack[i]);
        top++;
    }

    int choice;
    do {
        printf("\nStack Operations\n");
        printf("1. Push\n");
        printf("2. Pop\n");
        printf("3. Display\n");
        printf("4. Exit\n");
        printf("enter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("Enter element to push: ");
                scanf("%d", &element);
                push(element);
                break;
            case 2:
                pop();
                break;
            case 3:
                display();
                break;
            case 4:
                printf("Exiting program\n");
                break;
            default:
                printf("Invalid choice\n");
        }
    } while (choice != 4);

    return 0;
}
