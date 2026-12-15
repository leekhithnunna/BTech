void getNumTrains(struct Node* head, struct Node* head1)
{
    int count1=0,count =0;
    while(head != NULL)
    {
        head = head->next;
        count1++;
    }

    while(head1 != NULL)
    {
        head1 = head1->next;
        count++;
    }


    printf("\nnumber of trains in dataset 1: %d", count1);
    printf("\nnumber of trains in dataset 2: %d", count);
}