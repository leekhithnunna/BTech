class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_function(key)
        for item in self.table[index]:
            if item[0] == key:
                print(f"Updating key '{key}' with new value '{value}'")
                item[1] = value
                return
        print(f"Inserting key '{key}' with value '{value}'")
        self.table[index].append([key, value])

    def search(self, key):
        index = self.hash_function(key)
        for item in self.table[index]:
            if item[0] == key:
                print(f"Key '{key}' found with value '{item[1]}'")
                return item[1]
        print(f"Key '{key}' not found")
        return None

    def delete(self, key):
        index = self.hash_function(key)
        for i, item in enumerate(self.table[index]):
            if item[0] == key:
                print(f"Deleting key '{key}' with value '{item[1]}'")
                self.table[index].pop(i)
                return
        print(f"Key '{key}' not found, nothing to delete")

    def update(self, key, value):
        index = self.hash_function(key)
        for item in self.table[index]:
            if item[0] == key:
                print(f"Updating key '{key}' with new value '{value}'")
                item[1] = value
                return
        print(f"Key '{key}' not found, adding '{key}' with value '{value}'")
        self.table[index].append([key, value])

    def display(self):
        print("\nCurrent Hash Table:")
        for i, bucket in enumerate(self.table):
            print(f"Bucket {i}: ", end="")
            if bucket:
                print(" -> ".join(f"{key}: {value}" for key, value in bucket))
            else:
                print("Empty")


# Main program with menu
def main():
    hash_table = HashTable(size=5)

    while True:
        print("\nChoose an operation:")
        print("1. Insert")
        print("2. Search")
        print("3. Delete")
        print("4. Update")
        print("5. Display")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")

        if choice == '1':  # Insert
            key = input("Enter key to insert: ")
            value = input("Enter value to insert: ")
            hash_table.insert(key, value)

        elif choice == '2':  # Search
            key = input("Enter key to search: ")
            hash_table.search(key)

        elif choice == '3':  # Delete
            key = input("Enter key to delete: ")
            hash_table.delete(key)

        elif choice == '4':  # Update
            key = input("Enter key to update: ")
            value = input("Enter new value: ")
            hash_table.update(key, value)

        elif choice == '5':  # Display
            hash_table.display()

        elif choice == '6':  # Exit
            print("Exiting the program.")
            break

        else:
            print("Invalid choice. Please choose a number between 1 and 6.")

if __name__ == "__main__":
    main()
