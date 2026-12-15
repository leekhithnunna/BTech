void listUnique(struct Node** head)
{
   struct Node* temp1 = (*head) ;
   struct Node* temp2= (*head);
   struct Node* temp_head=NULL;
   int temp_key;

   temp_head= temp1->next;

    printf("\n  After deleting duplicate elements from the list");
   //if list contains only one element
   if(temp_head==NULL){
    return;
   }

   //list contains more than one element
   else
   {
    while(temp1!=NULL)
    {
       temp2=temp1->next;

       while(temp2!=NULL)
       {
           if(temp2->train_id == temp1->train_id )
           {
            if(abs(temp1->train_arrival_time- temp1->train_departure_time)< abs(temp2->train_arrival_time- temp2->train_departure_time)){

               temp_key=temp2->key;
               deleteNode(&(*head), temp_key);
               break;
            }

            else if(abs(temp1->train_arrival_time- temp1->train_departure_time)>abs(temp2->train_arrival_time- temp2->train_departure_time)){

              temp_key=temp1->key;
              deleteNode(&(*head), temp_key);
              break;
            }

           }
          temp2=temp2->next;
       }
       temp1=temp1->next;
   }

 }
 return ;
}

