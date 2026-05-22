# Interactive Cashier System (OOP Python)

A terminal-based restaurant cashier system built with Python. This project demonstrates core Object-Oriented Programming (OOP) principles including Abstraction, Inheritance, Encapsulation, and Polymorphism.

##  Features
- **View Menu:** Displays food and beverages with their base prices and specific properties.
- **Add to Order:** Interactive selection of items using their unique IDs with error handling for invalid inputs.
- **Dynamic Pricing:** Automatically calculates taxes and discounts based on the item category (Food vs. Beverages).
- **Print Receipt:** Generates a clean, terminal-friendly final receipt.

##  Technical Implementation (OOP Pillars)
1. **Abstraction (The Blueprint):** Uses Python's `abc` module to create a `MenuItem` base class with abstract methods `calculate_final_price()` and `display_info()`.
2. **Inheritance (Specialization):** `Food` and `Beverage` classes inherit from `MenuItem`, adding unique attributes like `allergy_warnings` and `size`.
3. **Encapsulation (Data Protection):** Sensitive data like `base_price` is protected using private attributes (`__base_price`) and modified safely via `@property` getters and setters with built-in validation.
4. **Polymorphism (Smart Behavior):** The `CustomerOrder` class loops through ordered items and calls `calculate_final_price()`. Food items add a 15% service fee, while beverages apply a 50% discount and a $1 sugar tax.

##  How to Run
1. Ensure you have Python 3.x installed on your machine.
2. Clone this repository.
3. Run the script from your terminal:
```bash
   python main.py
