#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 100

struct Employee {
    int id;
    char name[50];
    float salary;
};

struct Employee employees[MAX];
int count = 0;

void addEmployee() {
    if(count >= MAX) {
        printf("Maximum employee limit reached!\n");
        return;
    }
    printf("Enter employee ID: ");
    scanf("%d", &employees[count].id);
    printf("Enter employee name: ");
    scanf("%s", employees[count].name);
    printf("Enter employee salary: ");
    scanf("%f", &employees[count].salary);
    count++;
}

void displayEmployees() {
    if(count == 0) {
        printf("No employees to display!\n");
        return;
    }
    for(int i = 0; i < count; i++) {
        printf("Employee ID: %d\n", employees[i].id);
        printf("Employee Name: %s\n", employees[i].name);
        printf("Employee Salary: %.2f\n\n", employees[i].salary);
    }
}

void deleteEmployee() {
    int id;
    printf("Enter employee ID to delete: ");
    scanf("%d", &id);

    for(int i = 0; i < count; i++) {
        if(employees[i].id == id) {
            for(int j = i; j < count - 1; j++) {
                employees[j] = employees[j + 1];
            }
            count--;
            printf("Employee deleted successfully!\n");
            return;
        }
    }
    printf("Employee not found!\n");
}

int main() {
    int choice;

    while(1) {
        printf("1. Add Employee\n");
        printf("2. Display Employees\n");
        printf("3. Delete Employee\n");
        printf("4. Exit\n");
        printf("Enter your choice: ");
        scanf("%d", &choice);

        switch(choice) {
            case 1:
                addEmployee();
                break;
            case 2:
                displayEmployees();
                break;
            case 3:
                deleteEmployee();
                break;
            case 4:
                exit(0);
            default:
                printf("Invalid choice!\n");
        }
    }
    return 0;
}
