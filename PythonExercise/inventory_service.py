# inventory_service.py

import json
from product_model import Product

class InventoryService:
    def __init__(self):
        self.inventory = []
        self.filename = "inventory.json"
        self.load_from_file()  # Load saved data on start

    # SAVE TO FILE
    def save_to_file(self):
        """Saves current inventory to a JSON file"""
        data = [p.__dict__ for p in self.inventory]
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)
        print("Inventory saved successfully!\n")

    # LOAD FROM FILE
    def load_from_file(self):
        """Loads inventory from a JSON file if available"""
        try:
            with open(self.filename, "r") as f:
                data = json.load(f)
                self.inventory = [Product(p["product_id"], p["name"], p["price"], p["quantity"]) for p in data]
            print("Inventory loaded successfully!\n")
        except FileNotFoundError:
            print("No existing inventory found. Starting fresh.\n")
            self.inventory = []

    # ───────────────────────────────
    # CRUD + REPORT FUNCTIONS BELOW
    # ───────────────────────────────

    def add_product(self):
        # Loop until valid Product ID is entered
        while True:
            product_id = input("Enter Product ID: ").strip().upper()
            if not product_id:
                print("Error: Product ID cannot be empty.")
                continue
            if any(p.id == product_id for p in self.inventory):
                print("Error: Product ID already exists. Please enter a new one.")
                continue
            break

        # Loop until valid Product Name is entered
        while True:
            name = input("Enter Product Name: ").strip().title()
            if not name:
                print("Error: Product Name cannot be empty.")
                continue
            if any(p.name.lower() == name.lower() for p in self.inventory):
                print("Error: Product Name already exists. Please enter a different name.")
                continue
            break

        # Loop until valid price is entered
        while True:
            price_input = input("Enter Price: ").strip()
            if not price_input:
                print("Error: Price cannot be empty.")
                continue
            try:
                price = float(price_input)
                if price <= 0:
                    print("Error: Price must be greater than 0.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a valid number (e.g., 12.50).")
                continue
            break

        # Loop until valid quantity is entered
        while True:
            quantity_input = input("Enter Quantity: ").strip()
            if not quantity_input:
                print("Error: Quantity cannot be empty.")
                continue
            try:
                quantity = int(quantity_input)
                if quantity < 0:
                    print("Error: Quantity cannot be negative.")
                    continue
            except ValueError:
                print("Invalid input! Please enter a whole number (e.g., 10).")
                continue
            break

        # Create and save the product
        new_product = Product(product_id, name, price, quantity)
        self.inventory.append(new_product)
        self.save_to_file()  # Auto-save after adding
        print("Product added successfully!\n")

        # def add_product(self):
        #     product_id = input("Enter Product ID: ").strip()
        #     if any(p.id == product_id for p in self.inventory):
        #         print("Product ID already exists.")
        #         return

        #     name = input("Enter Product Name: ").strip()

        #     try:
        #         price = float(input("Enter Price: "))
        #         quantity = int(input("Enter Quantity: "))
        #         if price <= 0 or quantity < 0:
        #             raise ValueError
        #     except ValueError:
        #         print("Invalid input! Price and quantity must be positive numbers.")
        #         return

        #     new_product = Product(product_id, name, price, quantity)
        #     self.inventory.append(new_product)
        #     self.save_to_file()  # Auto-save after adding
        #     print("Product added successfully!\n")

    def update_quantity(self):
        product_id = input("Enter Product ID to update: ").strip()
        product = next((p for p in self.inventory if p.id == product_id), None)

        if not product:
            print("Product not found.")
            return

        try:
            new_qty = int(input(f"Enter new quantity for {product.name}: "))
            if new_qty < 0:
                raise ValueError
        except ValueError:
            print("Invalid input! Quantity must be positive.")
            return

        product.quantity = new_qty
        self.save_to_file()  # Auto-save after update
        print("Quantity updated successfully!\n")

    def display_products(self):
        if not self.inventory:
            print("No products found.\n")
            return
        print(f"\n{'ID':<8} {'Name':<15} {'Price':<10} {'Quantity':<10}")
        print("-" * 45)
        for p in self.inventory:
            print(p)
        print()

    def calculate_total_value(self):
        total = sum(p.get_total_value() for p in self.inventory)
        print(f"\nTotal Inventory Value: ₱{total:,.2f}\n")

    def generate_report(self):
        if not self.inventory:
            print("No products to report.\n")
            return

        low_stock = [p for p in self.inventory if p.quantity < 10]
        highest_stock = max(self.inventory, key=lambda p: p.quantity)
        avg_price = sum(p.price for p in self.inventory) / len(self.inventory)

        print("\nINVENTORY REPORT")
        print("-" * 45)

        print("\nLow Stock Products:")
        if low_stock:
            for p in low_stock:
                print(f"{p.name} ({p.quantity} units)")
        else:
            print("No porducts with low stock.")

        print(f"\nProduct with Highest Stock: {highest_stock.name} ({highest_stock.quantity} units)\n")
        print(f"Average Product Price: ₱{avg_price:.2f}\n")
