class TwoStacks:
    def __init__(self, size):
        self.size = size
        self.array = [None] * size  
        self.top1 = -1  
        self.top2 = size  

    def push1(self, value):
        if self.top1 < self.top2 - 1:  
            self.top1 += 1
            self.array[self.top1] = value
        else:
            print("Stack Overflow: No space to push in Stack 1")

    def push2(self, value):
        if self.top1 < self.top2 - 1:  
            self.top2 -= 1
            self.array[self.top2] = value
        else:
            print("Stack Overflow: No space to push in Stack 2")

    def pop1(self):
        if self.top1 >= 0:
            value = self.array[self.top1]
            self.top1 -= 1
            return value
        else:
            print("Stack Underflow: No elements in Stack 1")
            return None

    def pop2(self):
        if self.top2 < self.size:
            value = self.array[self.top2]
            self.top2 += 1
            return value
        else:
            print("Stack Underflow: No elements in Stack 2")
            return None

if __name__ == "__main__":

    size = int(input("Enter the size of the array: "))
    two_stacks = TwoStacks(size)

    print("Performing operations on the two stacks...")

    two_stacks.push1(5)
    two_stacks.push1(10)
    two_stacks.push1(15)

    two_stacks.push2(20)
    two_stacks.push2(25)
    two_stacks.push2(30)

    print("Popped from Stack 1:", two_stacks.pop1())  
    print("Popped from Stack 1:", two_stacks.pop1())  

    print("Popped from Stack 2:", two_stacks.pop2())  
    print("Popped from Stack 2:", two_stacks.pop2())  
    