#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stddef.h>
#include "node.h"
#include "insertion.h"
#include "deletion.h"
#include "getNumTrains.h"
#include "isEmpty.h"
#include "isFull.h"
#include "updateTrainStatus.h"
#include "getlongeststay.h"
#include "listUnique.h"
#include "listUnion.h"
#include "Intersection_of_Lists.h"
#include "List_Difference_of_Lists.h"
#include "List_Symmetric_Difference_of_Lists.h"
#include "ispresent.h"
#include "length.h"
#include "fileio.h"

#define CAPACITY 20

char class[5][40]={"AC-TEIR1","AC-TEIR2","AC-TEIR3","SLEEPER-CLASS","GENERAL"};

void printList(struct Node* head)
{
    // printf("\n Created Linked List\n");
    struct Node* temp = head;
    if(!head)
    {
        printf("\nList is empty.\n");
        return;
    }
    printf("\tID \t\t  TRAIN-NAME  \t\tARRIVAL-TIME \tDEPARTURE-TIME \t  KEY \t\t  CLASS \tCAPACITY  \t\t\n");
    int i=1;
    while (temp != NULL) {

        printf("\t%d \t\t  %s  \t %d:%d \t \t%d:%d \t \t  %d \t %s \t%d  \t\t",temp->train_id,temp->train_name, temp->train_arrival_time/100,temp->train_arrival_time%100, temp->train_departure_time/100,temp->train_departure_time%100,temp->key,temp->train_class, temp->train_capacity);

        if(strcmp(temp->train_status, "Delayed") == 0) printf("DELAY: %d", temp->delay);
        printf("\n");
        temp = temp->next;
        i++;
    }
}
int isok(char s[]){
    for(int i=0;i<5;i++){
        if(strcmp(class[i],s))return 1;
    }
    return 0;
}

int main()
{
    int a,b;
    char name[50],tclass[50];
    int id, capacity, arrival, departure, key,flag;
    struct Node* head = NULL;
    struct Node* head1 = NULL;
    struct Node* head3=NULL;


    while(a != -1)
    {

        printf("\n1. Insertion \n2. Deletion \n3. Show number of trains \
                \n4. Check if list is empty \n5. Check if list is full \n6. Update Train status \
                \n7. Get Longest Stay \n8. List unique \n9. List union \
                \n10. List intersection \n11. List difference \n12. List symmetric difference \
                \n13. printlist \n14. randomizelist \
                \n15. Store lists \n16. Load lists \
                \n-1.Exit \
                \n>: ");
        scanf("%d", &a);

        switch(a)
        {
            case 1:

                printf("enter train name: \n\t1. Rajdhani Express \n\t2. Duronto Express \n\t3. Vivek Express \n\t4. Humsafar Express \n\t5. Satbadi Express \n\t\tENTER CHOICE: ");
                scanf("%d",&b);
                switch(b)
                {
                    case 1:
                        strcpy(name,"Rajdhani Express");
                        id= 1234;
                        break;

                    case 2:
                        strcpy(name,"Duronto Express");
                        id= 2345;
                        break;

                    case 3:
                        strcpy(name,"Vivek Express");
                        id= 3456;
                        break;

                    case 4:
                        strcpy(name,"Humsafar Express");
                        id= 4567;
                        break;

                    case 5:
                        strcpy(name,"Satbadi Express");
                        id= 5678;
                        break;

                    default: printf("invalid choice");
                }
                printf("enter arrival time: ");
                while(1)
                {
                scanf("%d", &arrival);
                if(arrival<=2359 && arrival%100<=60){
                    break;
                }
                else{
                    printf("invalid arrival time!! please re enter: ");

                }}
                printf("enter departure time: ");
                while(1)
                {
                scanf("%d", &departure);
                if(departure<=2359&&arrival<=departure&& departure%100<=60){
                    break;
                }
                else{
                    printf("invalid departure time!! please re enter: ");

                }}



                printf("enter train capacity: ");
                scanf("%d", &capacity);

                printf("enter train class: ");
                while(1)
                {
                scanf("%s",tclass);
                //todo
                if(isok){
                    break;
                }
                else{
                    printf("invalid train class type !! please re enter one of them : ");

                }}


                //finding key
                key=(id*10000)+arrival;



                printf("enter which data set u want to insert : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                int cc;
                scanf("%d",&cc);
                switch(cc){
                    case 1:
                         flag=ispresent(&head,key);
                        if(flag){
                            struct Node *current=head;
                            while(current != NULL){
                                if (current->key==key){
                                    current->train_departure_time=departure;
                                    current->train_capacity=capacity;
                                    strcpy(current->train_class,tclass);

                                }
                                current = current->next;
                            }
                        }
                        else{
                            struct Node* new_node = newNode(id, name, key, arrival, departure, tclass, capacity);
                             sortedInsert(&head, new_node);
                        }

                        break;
                    case 2:
                         flag=ispresent(&head1,key);
                        if(flag){
                            struct Node *current=head1;
                            while(current != NULL){
                                if (current->key==key){
                                    current->train_departure_time=departure;
                                    current->train_capacity=capacity;
                                    strcpy(current->train_class,tclass);

                                }
                                current = current->next;
                            }
                        }
                        else{
                            struct Node* new_node = newNode(id, name, key, arrival, departure, tclass, capacity);
                             sortedInsert(&head1, new_node);
                        }

                        break;
                    default:
                        printf("Invalid choice");
                }

                printf("\nTrain successfully Inserted\n\nRecord-1: \n");
                printList(head);
                printf("\nRecord-2: \n");
                printList(head1);
                break;

            case 2:
                printf("enter train name: \n\t1. Rajdhani Express \n\t2. Duronto Express \n\t3. Vivek Express \n\t4. Humsafar Express \n\t5. Satbadi Express \n\t\tENTER CHOICE: ");
                scanf("%d",&b);

                switch(b)
                {
                    case 1:
                        strcpy(name,"Rajdhani Express");
                        id= 1234;
                        break;

                    case 2:
                        strcpy(name,"Duronto Express");
                        id= 2345;
                        break;

                    case 3:
                        strcpy(name,"Vivek Express");
                        id= 3456;
                        break;

                    case 4:
                        strcpy(name,"Humsafar Express");
                        id= 4567;
                        break;

                    case 5:
                        strcpy(name,"Satbadi Express");
                        id= 5678;
                        break;

                    default:
                        printf("Invalid choice");
                }

                printf("enter arrival time of train to be deleted from list: ");
                scanf("%d", &arrival);

                printf("enter which data set u want to delete : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                int dc;
                scanf("%d",&dc);

                key=(id*10000)+arrival;
                int flagdeletion=0;
                switch(dc)
                {
                case 1:
                        flagdeletion=deleteNode(&head,key);
                        printList(head);
                        break;
                case 2:
                        flagdeletion=deleteNode(&head1,key);
                        printList(head1);
                        break;
                default:
                        printf("Invalid choice. ");

                }


                if(flagdeletion==1)
                printf("Train successfully found and deleted");


                else
                printf("Train not found");


                break;

            case 3:
                getNumTrains(head,head1);
                break;

            case 4:
                isEmpty(head);
                isEmpty(head1);
                break;

            case 5:
                isFull(head, CAPACITY);
                isFull(head1, CAPACITY);
                break;

            case 6:
                printf("enter from which data set u want to update  : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                int choice;
                scanf("%d",&choice);
                switch(choice){
                    case 1:
                        if(head==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                            printList(head);
                          updateTrainStatus(&head);
                         }
                         break;

                    case 2:
                         if(head1==NULL){
                            printList(head1);
                         printf("\nList is empty\n");
                         }
                        else{
                          updateTrainStatus(&head1);
                         }
                         break;

                }
                //updateTrainStatus(&head);
                break;

            case 7:
                printf("enter from which data set u want to find longest stay  : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                //int choice;
                scanf("%d",&choice);
                switch(choice){
                    case 1:
                        if(head==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          freeList(&head3);
                          getlongeststay(head,&head3);
                          printList(head3);
                         }
                         break;

                    case 2:
                         if(head1==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          freeList(&head3);
                          getlongeststay(head1,&head3);
                          printList(head3);
                         }
                         break;

                }
                break;

            case 8:
                //listUnique(&head);
                printf("enter from which data set u want to delete duplicates : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                int ch;
                scanf("%d",&ch);
                switch(ch){
                    case 1:
                        if(head==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          listUnique(&head);
                          printf("\n\n");
                          printList(head);
                         }
                         break;

                    case 2:
                         if(head1==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          listUnique(&head1);
                          printf("\n\n");
                          printList(head1);
                         }
                         break;
                }
                break;

            case 9:
                freeList(&head3);
                listUnion(&head,&head1,&head3);
                printList(head3);
                break;

            case 10:
                // Intersection_of_Lists()
                freeList(&head3);
                Intersection_of_Lists(&head,&head1,&head3);
                printList(head3);
                break;

            case 11:
                freeList(&head3);
                List_Difference_of_Lists(&head,&head1,&head3);
                printList(head3);
                break;

            case 12:
                // List_Symmetric_Difference_of_Lists()
                freeList(&head3);
                List_Symmetric_Difference_of_Lists(&head,&head1,&head3);
                printList(head3);
                break;
            case 13:
                printf("enter from which data set u want to print : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                //int ch;
                scanf("%d",&ch);
                switch(ch){
                    case 1:
                        if(head==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          printf("\n");
                          printList(head);
                         }
                         break;

                    case 2:
                         if(head1==NULL){
                         printf("\nList is empty\n");
                         }
                        else{
                          printf("\n");
                          printList(head1);
                         }
                         break;
                }
                break;
            case 14:
                printf("enter  which data u want to randamize : \n\t1. dataset1 \n\t2. dataset2 \n\t\tENTER CHOICE: ");
                //int ch;
                scanf("%d",&ch);
                switch(ch){
                    case 1:
                        randi(&head);
                        printList(head);
                         break;

                    case 2:
                         randi(&head1);
                         printList(head1);
                         break;
                }
                break;
            case 15:
                store_linked_list_in_file(head, "list1.dat");
                store_linked_list_in_file(head1, "list2.dat");
                printf("\nLists stored in storage.\n");
                break;
            case 16:
                read_list_from_file(&head, "list1.dat");
                read_list_from_file(&head1, "list2.dat");
                printf("\nLists read from storage.\n");
                break;
            default:
                break;
        }
    }
freeList(&head1);
freeList(&head1);
freeList(&head3);
    return 0;
}
