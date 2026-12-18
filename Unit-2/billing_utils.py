# Custom Billing Module

from datetime import datetime

# Calculate Discount
def calculate_discount(amount):

    if amount >= 5000:
        discount = amount * 0.20

    elif amount >= 2000:
        discount = amount * 0.10

    elif amount >= 1000:
        discount = amount * 0.05

    else:
        discount = 0

    return discount


# Calculate GST
def calculate_gst(amount):
    return amount * 0.18


# Generate Invoice
def generate_invoice(cart, inventory):

    subtotal = 0

    print("\n========== SHOPPING INVOICE ==========")

    print("Product\t\tPrice\tQuantity\tTotal")

    for item in cart:

        name = item["name"]
        quantity = item["quantity"]
        price = inventory[name]["price"]

        total = price * quantity
        subtotal += total

        print(name, "\t", price, "\t", quantity, "\t\t", total)

    discount = calculate_discount(subtotal)

    taxable_amount = subtotal - discount

    gst = calculate_gst(taxable_amount)

    final_amount = taxable_amount + gst

    print("\nSubtotal:", subtotal)
    print("Discount:", discount)
    print("GST (18%):", gst)
    print("Final Amount:", round(final_amount, 2))

    print("Date & Time:", datetime.now())

    print("======================================")

    return final_amount