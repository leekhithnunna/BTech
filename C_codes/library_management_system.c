#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct Book {
    int id;
    char title[50];
    char author[50];
};

struct Book books[MAX];
int count = 0;

void addBook() {
    if(count >= MAX) {
        printf("Maximum book limit reached!\n");
        return;
    }
    printf("Enter book ID: ");
    scanf("%d", &books[count].id);
    printf("Enter book title: ");
    scanf("%s", books[count].title);
    printf("Enter book author: ");
    scanf("%s", books[count].author);
    count++;
}

void displayBooks() {
    if(count == 0) {
        printf("No books to display!\n");
        return;
    }
    for(int i = 0; i < count; i++) {
        printf("Book ID: %d\n", books[i].id);
        printf("Book Title: %s\n", books[i].title);
        printf("Book Author: %s\n\n", books[i].author);
    }
}

void deleteBook() {
    int id;
    printf("Enter book ID to delete: ");
    scanf("%d", &id);

    for(int i = 0; i < count; i++) {
        if(books[i].id == id) {
            for(int j = i; j < count - 1; j++) {
                books[j] = books[j + 1];
            }
            count--;
            printf("Book deleted successfully!\n");
            return;
        }
    }
    printf("Book not found!\n");
}

int main() {
    int choice;

    while(1) {
        printf("1. Add Book\n");
        printf("2. Display Books\n");
        printf("3. Delete Book\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1:
                addBook();
                break;
            case 2:
                displayBooks();
                break;
            case 3:
                deleteBook();
                break;
            case 4:
                exit(0);
            default:
                printf("Invalid choice!\n");
        }
    }
    return 0;
}
