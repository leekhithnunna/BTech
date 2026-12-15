#include <stdio.h>
#include <stdlib.h>
#include "node.h"

void store_linked_list_in_file(struct Node *head, char file_name[])
{
    FILE *fp;
    fp = fopen(file_name, "w");
    while(head)
    {
        fwrite(head, sizeof(struct Node), 1, fp);
        head = head->next;
    }
    fclose(fp);
}

void read_list_from_file(struct Node **headptr, char file_name[])
{
    struct Node *head = NULL, *temp2;
    struct Node *temp = (struct Node *)malloc(sizeof(struct Node));
    FILE *fp;
    fp = fopen(file_name, "r");
    while(fread(temp, sizeof(struct Node), 1, fp))
    {
        if(!head)
        {
            head = (struct Node *)malloc(sizeof(struct Node));
            head->key = temp->key;
            head->train_id = temp->train_id;
            head->train_capacity = temp->train_capacity;
            head->train_arrival_time = temp->train_arrival_time;
            head->train_departure_time = temp->train_departure_time;
            head->delay = temp->delay;
            strcpy(head->train_name, temp->train_name);
            strcpy(head->train_class, temp->train_class);
            strcpy(head->train_status, temp->train_status);
            head->next = NULL;
        }
        else
        {
            temp2 = head;
            while(temp2->next) temp2 = temp2->next;
            temp2->next = (struct Node *)malloc(sizeof(struct Node));
            // temp2->next->data = temp->data;
            temp2->next->key = temp->key;
            temp2->next->train_id = temp->train_id;
            temp2->next->train_capacity = temp->train_capacity;
            temp2->next->train_arrival_time = temp->train_arrival_time;
            temp2->next->train_departure_time = temp->train_departure_time;
            temp2->next->delay = temp->delay;
            strcpy(temp2->next->train_name, temp->train_name);
            strcpy(temp2->next->train_class, temp->train_class);
            strcpy(temp2->next->train_status, temp->train_status);
            temp2->next->next = NULL;
        }
    }
    (*headptr) = head;
    fclose(fp);
}