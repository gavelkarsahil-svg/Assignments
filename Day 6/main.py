while True:

    print("\n===== PYKART LOGIN =====")

    username = input("Enter username: ")
    email = input("Enter email ID: ")
    password = input("Enter password: ")

    print("\nWelcome to PyKart,", username)

    while True:

        print("\n===== AVAILABLE PRODUCTS =====")
        print("1. Mobile - Rs.15000")
        print("2. Laptop - Rs.45000")
        print("3. Mouse - Rs.500")
        print("4. Keyboard - Rs.1000")

        choice = int(input("\nSelect a product (1-4): "))

        if choice == 1:
            product = "Mobile"
            price = 15000

        elif choice == 2:
            product = "Laptop"
            price = 45000

        elif choice == 3:
            product = "Mouse"
            price = 500

        elif choice == 4:
            product = "Keyboard"
            price = 1000

        else:
            print("Invalid product selection!")
            continue

        qty = int(input("Enter quantity: "))

        if qty <= 0:
            print("Please enter a valid quantity.")
            continue

        print("\n===== PRODUCT DETAILS =====")
        print("Product:", product)
        print("Quantity:", qty)
        print("Price per item: Rs.", price)
        print("Selected product successfully!")

        print("\nWhat do you want to do?")
        print("1. Add to cart")
        print("2. Buy now")

        action = int(input("Enter your choice: "))

        if action == 1:
            print("Product added to cart!")
            print("Continue shopping...")

        elif action == 2:
            print("Proceeding to payment...")
            break

        else:
            print("Invalid choice!")

    print("\n===== PAYMENT =====")
    print("1. Credit Card")
    print("2. GPay")

    payment = int(input("Select payment method: "))

    if payment == 1:
        print("Payment through Credit Card selected.")

    elif payment == 2:
        print("Payment through GPay selected.")

    else:
        print("Invalid payment method!")

    print("\nThank you for shopping with PyKart!")
    break
