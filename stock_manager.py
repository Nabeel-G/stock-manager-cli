import json
try:   
    with open("stock.json", "r") as file:
        stock = json.load(file)
except FileNotFoundError:
    stock = {
        "BMW Original Bonnet Badge": {"quantity": 10, "price": 90},
        "VW Badge": {"quantity": 15, "price": 50}
    }

while True:
    print("\n --- Stock Manager---")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. View Stock")
    print("4. Calculate Total Stock Value")
    print("5. Exit")
    print("6. Delete Product")

    choice = (input("Enter your choice: "))
    print("you entered:", choice)
    print("type of choice:", type(choice))

    if choice == "1":
        name = input("Enter Product Name: ")
       
        if name in stock:
            response = input("Product already exists, do you want to update quantity? (y/n): " )

            if response.lower() == "y":
                new_quantity = int(input("Enter New Quantity: "))
                stock[name]["quantity"] = new_quantity
                print("Quantity updated successfully!")
            else:
                print("Product not added.")
        else:
            quantity = int(input("Enter Quantity: "))
            price = float(input("Enter Price: "))

            stock[name] = {"quantity": quantity, "price": price}
            print(f"{name} added successfully!")
        
    elif choice == "2":
        name = input("Enter Product Name: ")
        if name in stock:
            while True:
                try:
                    new_quantity = int(input("Enter New Quantity: "))
                    break
                except ValueError:
                    print("Invalid input. Please enter a valid integer.")
            stock[name]["quantity"] = new_quantity
            print(f"Quantity of {name} updated successfully!")
        else:
            print(f"{name} not found in stock.")

    elif choice == "3":
        if not stock:
            print("No products in stock.")
        else:
            print("\nCurrent Stock:")
            for name, details in stock.items():
                print(f"{name}: Quantity: {details['quantity']}, Price: ${details['price']:.2f}")

    elif choice == "4":
        total_value = 0
        for details in stock.values():
            total_value += details["quantity"] * details["price"]
        print(f"Total Stock Value: ${total_value:.2f}")
        
    elif choice == "5":
        print("exiting...")
        with open("stock.json", "w") as file:
            json.dump(stock, file, indent=4)
        break

    elif choice == "6":
        name = input("Enter product name to delete: ")
    if name in stock:
        del stock[name]
        print(f"{name} deleted successfully.")
    else:
        print("Product not found.")

 
    