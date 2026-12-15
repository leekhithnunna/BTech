def display_hash(hashTable): 
	for i in range(len(hashTable)): 
		print(i, end = " ") 
		for j in hashTable[i]: 
			print("-->", end = " ") 
			print(j, end = " ") 	
		print() 
HashTable = [[] for _ in range(10)] 
 
def Hashing(keyvalue): 
	return keyvalue % len(HashTable) 
 
def insert(Hashtable, keyvalue, value): 
	hash_key = Hashing(keyvalue) 
	Hashtable[hash_key].append(value) 

insert(HashTable, 8, 'Allahabad') 
insert(HashTable, 3, 'Mumbai') 
insert(HashTable, 13, 'Mathura') 
insert(HashTable, 4, 'Delhi') 
insert(HashTable, 6, 'Punjab') 
insert(HashTable, 10, 'Noida') 

display_hash (HashTable) 
