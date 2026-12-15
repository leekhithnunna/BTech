class MinMaxStack:
    def __init__(self):
        self.main_stack = []  
        self.min_stack = []   
        self.max_stack = []   

    def push(self, value):

        self.main_stack.append(value)

        if not self.min_stack or value <= self.min_stack[-1]:
            self.min_stack.append(value)
        else:
            self.min_stack.append(self.min_stack[-1])

        if not self.max_stack or value >= self.max_stack[-1]:
            self.max_stack.append(value)
        else:
            self.max_stack.append(self.max_stack[-1])

    def pop(self):
        if self.main_stack:
            self.min_stack.pop()  
            self.max_stack.pop()  
            return self.main_stack.pop()  
        else:
            print("Stack Underflow: No elements in the stack")
            return None

    def get_min(self):

        if self.min_stack:
            return self.min_stack[-1]
        else:
            print("Stack is empty: No minimum element")
            return None

    def get_max(self):

        if self.max_stack:
            return self.max_stack[-1]
        else:
            print("Stack is empty: No maximum element")
            return None

if __name__ == "__main__":
    stack = MinMaxStack()

    while True:
        print("\nChoose an operation:")
        print("1. Push")
        print("2. Pop")
        print("3. Get Minimum")
        print("4. Get Maximum")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            value = int(input("Enter the value to push onto the stack: "))
            stack.push(value)
            print("Pushed", value, "onto the stack.")
        elif choice == '2':
            popped_value = stack.pop()
            if popped_value is not None:
                print("Popped", popped_value, "from the stack.")
        elif choice == '3':
            min_value = stack.get_min()
            if min_value is not None:
                print("Minimum element in the stack:", min_value)
        elif choice == '4':
            max_value = stack.get_max()
            if max_value is not None:
                print("Maximum element in the stack:", max_value)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice, Please enter a number between 1 and 5.")
