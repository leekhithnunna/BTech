

int deleteNode(struct Node** head_ref, int key)
{
    struct Node *temp = *head_ref, *prev;

    // for head node with key
    if (temp != NULL && temp->key == key) {
        *head_ref = temp->next; // Changed head
        free(temp); // free old head
        return 1;

    }

    //traversing
    while (temp != NULL && temp->key != key) {
        prev = temp;
        temp = temp->next;
    }

    // key not present
    if (temp == NULL)
    {
        return 0;
    }

    // Unlink the node from linked list
    prev->next = temp->next;
    return 1;
    free(temp); // Free memory


}
void freeList(struct Node** head)
{
   struct Node* tmp;

   while (*head != NULL)
    {
       tmp = *head;
       *head = (*head)->next;
       free(tmp);
    }

}