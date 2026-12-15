class DoubleHashing:
    def __init__(self, size):
        self.size = size
        self.hashTable = [-1] * size 
    def hash1(self, key):
        return key % 13

    def hash2(self, key):
        return 7 - (key % 7)

    def insert(self, key):
        index = self.hash1(key)
        stepSize = self.hash2(key)
        print(f"Inserting key {key}:")

        if self.hashTable[index] == -1:
            print(f"Placed at index {index} (No collision)")
        else:
            print(f"Collision at index {index}, trying double hashing...")

        while self.hashTable[index] != -1:
            print(f"Index {index} is occupied, moving {stepSize} steps ahead.")
            index = (index + stepSize) % self.size

        print(f"Placed key {key} at index {index}\n")
        self.hashTable[index] = key

    def display(self):
        print("\nFinal Hash Table:")
        for i in range(self.size):
            if self.hashTable[i] != -1:
                print(f"Index {i}: {self.hashTable[i]}")
            else:
                print(f"Index {i}: empty")

if __name__ == "__main__":
    hashTable = DoubleHashing(13) 
    keys = [18, 41, 22, 44] 
    for key in keys:
        hashTable.insert(key)
    hashTable.display()
