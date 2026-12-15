void getlongeststay(struct Node* head_ref,struct Node** head_list)
{
   int maximum=abs(head_ref->train_arrival_time-head_ref->train_departure_time),diff;
   struct Node* temp= head_ref;

   while(temp!= NULL){

       diff=abs(temp->train_arrival_time - temp->train_departure_time);

       if(maximum == diff){
           struct Node* new_node = newNode(temp->train_id, temp->train_name, temp->key, temp->train_arrival_time, temp->train_departure_time, temp->train_class, temp->train_capacity);
           sortedInsert(head_list, new_node);
       }

       else if(maximum<diff){
        maximum=diff;
        freeList(head_list);
        struct Node* new_node = newNode(temp->train_id, temp->train_name, temp->key, temp->train_arrival_time, temp->train_departure_time, temp->train_class, temp->train_capacity);
        sortedInsert(head_list, new_node);
       }

       temp=temp->next;
   }

   int max_hrs= maximum/100,max_mins=maximum%100;

   if( (max_mins)>=60 ){
    max_mins= max_mins-40;
   }

   printf("\nMAXIMUM STAY TIME IS : %d hrs %d mins\n",max_hrs,max_mins);
   printf("\nDetails of Train with longest stay is :  \n\n");
   return;
}
