#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct Student {
    int id;
    char name[50];
    int age;
};

struct Student students[MAX];
int count = 0;

void addStudent() {
    if(count >= MAX) {
        printf("Maximum student limit reached!\n");
        return;
    }
    printf("Enter student ID: ");
    scanf("%d", &students[count].id);
    printf("Enter student name: ");
    scanf("%s", students[count].name);
    printf("Enter student age: ");
    scanf("%d", &students[count].age);
    count++;
}

void displayStudents() {
    if(count == 0) {
        printf("No students to display!\n");
        return;
    }
    for(int i = 0; i < count; i++) {
        printf("Student ID: %d\n", students[i].id);
        printf("Student Name: %s\n", students[i].name);
        printf("Student Age: %d\n\n", students[i].age);
    }
}

void deleteStudent() {
    int id;
    printf("Enter student ID to delete: ");
    scanf("%d", &id);

    for(int i = 0; i < count; i++) {
        if(students[i].id == id) {
            for(int j = i; j < count - 1; j++) {
                students[j] = students[j + 1];
            }
            count--;
            printf("Student deleted successfully!\n");
            return;
        }
    }
    printf("Student not found!\n");
}

int main() {
    int choice;

    while(1) {
        printf("1. Add Student\n");
        printf("2. Display Students\n");
        printf("3. Delete Student\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1:
                addStudent();
                break;
            case 2:
                displayStudents();
                break;
            case 3:
                deleteStudent();
                break;
            case 4:
                exit(0);
            default:
                printf("Invalid choice!\n");
        }
    }
    return 0;
}
