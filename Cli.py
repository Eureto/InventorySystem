import sys
from Inventory import Inventory
from Electronics import Electronics
from Grocery import Grocery
from Exceptions import InventoryException
from FreeFunctions import most_expensive, below_quantity_threshold, sort_items

def main():
    inventory = Inventory()
    
    menu = """
    --- Inventory Management System ---
    1. Add Electronics
    2. Add Grocery
    3. Remove Item
    4. Update Quantity
    5. Display Inventory
    6. Read from File
    7. Write to File
    8. Find Most Expensive Item
    9. Find Items Below Quantity Threshold
    10. Sort by Price
    11. Exit
    """

    while True:
        print(menu)
        choice = input("Select an option: ").strip()

        try:
            match choice:
                case "1":
                    item_id = input("Enter ID: ")
                    name = input("Enter Name: ")
                    qty = int(input("Enter Quantity: "))
                    price = float(input("Enter Price: "))
                    warranty = int(input("Enter Warranty (months): "))
                    inventory.add_item(Electronics(item_id, name, qty, price, warranty))
                    print("Electronics added successfully.")

                case "2":
                    item_id = input("Enter ID: ")
                    name = input("Enter Name: ")
                    qty = int(input("Enter Quantity: "))
                    price = float(input("Enter Price: "))
                    expiry = input("Enter Expiration Date (YYYY-MM-DD): ")
                    inventory.add_item(Grocery(item_id, name, qty, price, expiry))
                    print("Grocery added successfully.")

                case "3":
                    item_id = input("Enter ID to remove: ")
                    inventory.remove_item(item_id)
                    print(f"Item {item_id} removed.")

                case "4":
                    item_id = input("Enter ID to update: ")
                    qty = int(input("Enter new quantity: "))
                    inventory.update_quantity(item_id, qty)
                    print("Quantity updated.")

                case "5":
                    print("\n--- Current Inventory ---")
                    inventory.display_inventory()

                case "6":
                    filename = input("Enter filename to read from: ")
                    inventory.read_from_file(filename)
                    print("Data loaded successfully.")

                case "7":
                    filename = input("Enter filename to save to: ")
                    inventory.write_to_file(filename)
                    print("Data saved successfully.")

                case "8":
                    if len(inventory) == 0:
                        print("Inventory is empty.")
                    else:
                        item = most_expensive(inventory)
                        print(f"Most Expensive: {item.display()}")

                case "9":
                    threshold = int(input("Enter quantity threshold: "))
                    results = below_quantity_threshold(inventory, threshold)
                    print(f"\n--- Items below {threshold} ---")
                    for item in results:
                        print(item.display())

                case "10":
                    sorted_list = sort_items(inventory, key_fn=lambda x: x.price)
                    print("\n--- Items sorted by Price ---")
                    for item in sorted_list:
                        print(item.display())

                case "11":
                    print("Exiting application.")
                    sys.exit(0)

                case _:
                    print("Invalid choice. Please select 1-11.")

        except ValueError as e:
            print(f"Input Error: Please ensure numbers are entered correctly. ({e})")
        except InventoryException as e:
            print(f"Inventory Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nApplication stopped by user.")
        sys.exit(0)
