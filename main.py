from abc import ABC, abstractmethod

class MenuItem(ABC):
    def __init__(self, item_id, name, base_price):
        self.item_id = item_id
        self.name = name

        self.__base_price = None
        self.base_price = base_price  
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, value):
        if isinstance(value, (int, float)) and value >= 0:
            self.__base_price = float(value)
        else:
            raise ValueError("Price must be a positive number.")

    @property
    def is_available(self):
        return self.__is_available

    @is_available.setter
    def is_available(self, status):
        if isinstance(status, bool):
            self.__is_available = status
        else:
            raise ValueError("Availability must be True or False.")

    @abstractmethod
    def calculate_final_price(self):
        """Must be implemented by subclasses to calculate final price"""
        pass

    @abstractmethod
    def display_info(self):
        """Must be implemented by subclasses to display item info"""
        pass

class Food(MenuItem):
    def __init__(self, item_id, name, base_price, allergy_warnings):
        super().__init__(item_id, name, base_price)
        self.allergy_warnings = allergy_warnings

    def calculate_final_price(self):
        return self.base_price * 1.15

    def display_info(self):
        warning = f" [Allergy: {self.allergy_warnings}]" if self.allergy_warnings else ""
        return f"[{self.item_id}] {self.name} (Food) - ${self.base_price:.2f}{warning}"

class Beverage(MenuItem):
    def __init__(self, item_id, name, base_price, size):
        super().__init__(item_id, name, base_price)
        self.size = size

    def calculate_final_price(self):
        return (self.base_price * 0.50) + 1.00

    def display_info(self):
        return f"[{self.item_id}] {self.name} (Size: {self.size}) - ${self.base_price:.2f}"

class CustomerOrder:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def print_receipt(self):
        print("\n" + "="*35)
        print("         FINAL RECEIPT")
        print("="*35)
        total = 0
        for item in self.items:
            final_price = item.calculate_final_price()
            total += final_price
            print(f"{item.name.ljust(20)} ${final_price:.2f}")
        print("-" * 35)
        print(f"TOTAL AMOUNT DUE:    ${total:.2f}")
        print("="*35 + "\n")


def main():

    menu = [
        Food("F1", "Beef Burger", 10.0, "Contains Gluten"),
        Food("F2", "Caesar Salad", 8.0, "Dairy (Cheese)"),
        Beverage("B1", "Iced Cola", 4.0, "Large"),
        Beverage("B2", "Orange Juice", 5.0, "Medium")
    ]
    
    order = CustomerOrder()

    while True:
        print("\n--- Restaurant Cashier System ---")
        print("[1] View Menu")
        print("[2] Add to Order")
        print("[3] View Current Order")
        print("[4] Print Final Receipt")
        print("[5] Exit")
        
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            print("\n--- Current Menu ---")
            for item in menu:
                if item.is_available:
                    print(item.display_info())
                    
        elif choice == '2':
            item_query = input("Enter the ID of the item to add (e.g., F1, B2): ").strip().upper()
            selected_item = next((item for item in menu if item.item_id == item_query), None)
            
            if selected_item:
                order.add_item(selected_item)
                print(f"✅ Successfully added '{selected_item.name}' to your order.")
            else:
                print("❌ Error: Invalid Item ID. Please check the menu and try again.")
                
        elif choice == '3':
            print("\n--- Current Order Items ---")
            if not order.items:
                print("Your order is currently empty.")
            else:
                for item in order.items:
                    print(f"- {item.name} (Base Price: ${item.base_price:.2f})")
                    
        elif choice == '4':
            if not order.items:
                print("\n❌ Cannot print a receipt for an empty order.")
            else:
                order.print_receipt()
                order = CustomerOrder()  
                
        elif choice == '5':
            print("\nExiting the system. Have a great day!")
            break
            
        else:
            print("\n❌ Invalid input. Please just type a number from 1 to 5.")

if __name__ == "__main__":
    main()
