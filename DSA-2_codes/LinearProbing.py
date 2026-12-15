def display_hash(HashTable):
    for i in range(len(HashTable)):
        print(f"{i} --> {HashTable[i]}")
        
HashTable = [None for _ in range(10)] 
def Hashing(keyvalue):
    return keyvalue % len(HashTable)
 
def insert(HashTable, keyvalue, value):
    hash_key = Hashing(keyvalue)
    original_hash_key = hash_key

    while HashTable[hash_key] is not None:
        if (hash_key + 1) % len(HashTable) == original_hash_key:
            print("Hash table is full.")
            return
        hash_key = (hash_key + 1) % len(HashTable)
    HashTable[hash_key] = value

insert(HashTable, 8, 'Allahabad')
insert(HashTable, 3, 'Mumbai')
insert(HashTable, 13, 'Mathura')
insert(HashTable, 4, 'Delhi')
insert(HashTable, 6, 'Punjab')
insert(HashTable, 10, 'Noida')

display_hash(HashTable)
