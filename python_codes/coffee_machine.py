class CoffeeMachine:
    def __init__(self):
        self.menu = {
            "espresso": 1.50,
            "latte": 2.50,
            "cappuccino": 3.00
        }
        self.inventory = {
            "espresso": 10,
            "latte": 10,
            "cappuccino": 10
        }
        self.balance = 0.0

    def display_menu(self):
        print("Menu:")
        for coffee, price in self.menu.items():
            print(f"{coffee.capitalize()}: ${price}")

    def select_coffee(self):
        self.display_menu()
        choice = input("Please select a coffee: ").lower()
        if choice in self.menu:
            return choice
        else:
            print("Invalid choice. Please try again.")
            return self.select_coffee()

    def process_payment(self, coffee):
        price = self.menu[coffee]
        print(f"The price for {coffee} is ${price}.")
        payment = float(input("Please insert money: $"))
        if payment < price:
            print("Insufficient funds. Please try again.")
            return self.process_payment(coffee)
        else:
            self.balance += price
            change = payment - price
            if change > 0:
                print(f"Here is your change: ${change:.2f}")
            return True

    def dispense_coffee(self, coffee):
        if self.inventory[coffee] > 0:
            self.inventory[coffee] -= 1
            print(f"Dispensing your {coffee}. Enjoy!")
        else:
            print(f"Sorry, {coffee} is out of stock.")
    
    def start(self):
        while True:
            coffee = self.select_coffee()
            if self.process_payment(coffee):
                self.dispense_coffee(coffee)
            cont = input("Would you like to order another coffee? (yes/no): ").lower()
            if cont != "yes":
                break

if __name__ == "__main__":
    machine = CoffeeMachine()
    machine.start()
