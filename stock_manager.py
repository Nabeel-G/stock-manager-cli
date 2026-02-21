stock = {
    "BMW Original Bonnet Badge": {"quantity": 10, "price": 90}
}

while True:
    print("\n --- Stock Manager---")
    print("1. Add Product")
    print("2. Update Quantity")
    print("3. View Stock")
    print("4. Calculate Total Stock Value")
    print("5. Exit")

    choice = (input("Enter your choice: "))
    print("you entered:", choice)
    print("type of choice:", type(choice))

    if choice == "1":
        name = input("Enter Product Name: ")
        quantity = int(input("Enter Quantity: "))
        price = float(input("Enter Price per unit:"))

        stock[name] = {"quantity": quantity, "price": price}

        print(f"{name} added successfully!")
        
    elif choice == "2":
        print("update quantity selected")
    elif choice == "3":
        print("view stock selected")
    elif choice == "4":
        print("calculate total value selected")
    elif choice == "5":
        print("exiting...")
        break
    else:
        print("invalid choice, please try again")
   