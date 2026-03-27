inventory = []

# Function to add a product
def add_product():
    
    # Ask user for product data
    name = input("Enter the product name: ")
    
    # Price validation
    price = input("Enter the product price: ")
    if not price.isdigit() or int(price) <= 0:
        print("Error: Price must be a positive number.")
        return
    
    # Quantity validation
    quantity = input("Enter the product quantity: ")
    if not quantity.isdigit() or int(quantity) <= 0:
        print("Error: Quantity must be a positive number.")
        return
    
    # Create a dictionary and add it to the list
    product = {"name": name, "price": int(price), "quantity": int(quantity)}
    inventory.append(product)
    print(f"Product '{name}' added successfully.")

# Function to show inventory
def show_inventory():
    if len(inventory) == 0:
        print("The inventory is empty.")
    else:
        print("\n--- Current Inventory ---")
        for product in inventory:
            print(f"Product: {product['name']} | Price: {product['price']} | Quantity: {product['quantity']}")

# Function to calculate statistics
def calculate_statistics():
    if len(inventory) == 0:
        print("No products available to calculate statistics.")
    else:
        total_value = sum(p["price"] * p["quantity"] for p in inventory)
        total_quantity = sum(p["quantity"] for p in inventory)
        print("\n--- Inventory Statistics ---")
        print(f"Total inventory value: {total_value}")
        print(f"Total quantity of products: {total_quantity}")

# Main menu
def menu():
    option = ""  # Initial empty state
    while option != "4":  # Repeat until user chooses to exit
        print("\n--- Inventory Menu ---")
        print("1. Add product")
        print("2. Show inventory")
        print("3. Calculate statistics")
        print("4. Exit")
        
        option = input("Select an option: ")
        
        if option == "1":
            add_product()
        elif option == "2":
            show_inventory()
        elif option == "3":
            calculate_statistics()
        elif option == "4":
            print("Exiting system. Thank you for using the inventory!")
        else:
            print("Invalid option. Please try again.")

# Program execution
menu()
