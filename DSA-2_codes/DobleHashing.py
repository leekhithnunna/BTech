def display_hash(HashTable):
    for i in range(len(HashTable)):
        print(f"{i} --> {HashTable[i]}")
        
HashTable = [None for _ in range(13)]

def hash1(k):
    return k % 13

def hash2(k):
    return 7 - (k % 7) 

def insert(HashTable, keyvalue, value):
    hash_key = hash1(keyvalue)
    step_size = hash2(keyvalue) 
    j = 0  

    while HashTable[hash_key] is not None:
        j += 1
        hash_key = (hash1(keyvalue) + j * step_size) % len(HashTable)
        if j >= len(HashTable):
            print("Hash table is full.")
            return
    HashTable[hash_key] = value
insert(HashTable, 18, 'Allahabad')
insert(HashTable, 41, 'Mumbai')
insert(HashTable, 22, 'Mathura')
insert(HashTable, 44, 'Delhi')
display_hash(HashTable)
