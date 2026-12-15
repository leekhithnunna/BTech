#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main() {
    pid_t pid;
    int num;
    
    printf("Enter a number to check if it's prime: ");
    scanf("%d", &num);
    
    pid = fork();  // Create a child process
    
    if (pid < 0) {
        printf("Fork failed!\n");
        return 1;
    } else if (pid == 0) {
        // In child process
        char num_str[10];
        sprintf(num_str, "%d", num);
        execlp("./prime", "prime", num_str, NULL);
        // If execlp fails
        printf("execlp failed!\n");
        exit(1);
    } else {
        // In parent process
        wait(NULL);  // Wait for the child process to complete
    }
    
    return 0;
}
