# Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils


# Store Inventory
inventory = {

    "Laptop": {
        "name": "Laptop",
        "price": 50000,
        "stock": 10,
        "category": "Electronics"
    },

    "Mobile": {
        "name": "Mobile",
        "price": 20000,
        "stock": 15,
        "category": "Electronics"
    },

    "Shoes": {
        "name": "Shoes",
        "price": 2000,
        "stock": 20,
        "category": "Fashion"
    },

    "Watch": {
        "name": "Watch",
        "price": 3000,
        "stock": 10,
        "category": "Fashion"
    }
}


# Shopping Cart
cart = []

purchased_categories = set()

promo_items = {"Electronics", "Fashion", "Accessories"}


while True:

    print("\n===== RETAIL INVENTORY SYSTEM =====")

    print("1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Check Promotions")
    print("5. Generate Bill")
    print("6. Exit")

    try:
        choice = int(input("Enter choice: "))

    except ValueError:
        print("Enter a valid number!")
        continue

    # View Products
    if choice == 1:

        print("\nAvailable Products:")

        for name, details in inventory.items():

            print(
                name,
                "Price:", details["price"],
                "Stock:", details["stock"],
                "Category:", details["category"]
            )

    # Add to Cart
    elif choice == 2:

        name = input("Enter product name: ").title()

        if name not in inventory:
            print("Product not available!")
            continue

        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Invalid quantity!")
            continue

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

        if quantity > inventory[name]["stock"]:
            print("Insufficient stock!")
            continue

        inventory[name]["stock"] -= quantity

        cart.append({
            "name": name,
            "quantity": quantity
        })

        purchased_categories.add(
            inventory[name]["category"]
        )

        print("Product added successfully!")

    # View Cart
    elif choice == 3:

        print("\nShopping Cart:")

        if not cart:
            print("Cart is empty!")

        else:
            for item in cart:

                print(
                    item["name"],
                    "Quantity:", item["quantity"]
                )

    # Check Promotions
    elif choice == 4:

        print("\nPurchased Categories:")
        print(purchased_categories)

        print("\nPromotional Categories:")
        print(promo_items)

        print("\nEligible Categories:")

        print(purchased_categories.intersection(promo_items))

        print("\nOther Promotional Categories:")

        print(promo_items.difference(purchased_categories))

    # Generate Bill
    elif choice == 5:

        if not cart:
            print("Cart is empty!")

        else:

            billing_utils.generate_invoice(
                cart, inventory
            )

            cart.clear()

    # Exit
    elif choice == 6:

        print("Thank you for shopping!")

        break

    else:

        print("Invalid choice!")