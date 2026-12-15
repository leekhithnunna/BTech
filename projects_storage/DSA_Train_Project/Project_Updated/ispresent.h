#  include<stdio.h>
# include<stdlib.h>
#include <time.h>



int ispresent(struct Node** head,int key){
    int flag=0;
                struct Node *temp = (*head);
                while(temp != NULL)
                {
                    if(temp->key==key)
                    {
                        printf("\nEntry already exists, updating value\n");
                        flag=1;
                        break;
                    }

                    temp = temp->next;
                }
            return flag;
}
int ary[24];
int id[5]={1234,2345,3456,4567,5678};char train_name[5][40]={"Rajdhani Express","Duronto Express","Vivek Express","Humsafar Express","Satbadi Express"};char class1[5][40]={"AC-TEIR1","AC-TEIR2","AC-TEIR3","SLEEPER-CLASS","GENERAL"};
void randi(struct Node** head){
    srand ( time(NULL) );
    ary[0]=59;
for(int i=1;i<24;i++){
    ary[i]+=ary[i-1]+100;
}
for(int i=0;i<20;i++){
int k=rand()%5;
int ar=rand()%24;
int dr=rand()%24;
// while(ary[ar]<=ary[dr]){
//     dr=rand()%24;
// }

int key=(id[k]*10000)+ary[ar];
int capacity=rand()%500;
struct Node* new_node = newNode(id[k], train_name[k], key, ary[ar], ary[dr], class1[rand()%5], capacity);
sortedInsert(head, new_node);
}
}
