from inventory_service import InventoryService

def show_menu():
    print("""
INVENTORY MANAGEMENT SYSTEM
1. Add a New Product
2. Update Product Quantity
3. Display Product List3

4. Calculate Total Inventory Value
5. Generate Inventory Report
6. Exit
""")

def main():
    service = InventoryService()

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == '1':
            service.add_product()
        elif choice == '2':
            service.update_quantity()
        elif choice == '3':
            service.display_products()
        elif choice == '4':
            service.calculate_total_value()
        elif choice == '5':
            service.generate_report()
        elif choice == '6':
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please select between 1-6.\n")

if __name__ == "__main__":
    main()
