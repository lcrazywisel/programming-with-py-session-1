









import random
from data import products, cart, discount_codes
from utils import line, money, select_option
from cart import show_cart, calculate_total

def automatic_discount(total):
    if total >= 20000000:
        return 15
    elif total >= 10000000:
        return 10
    elif total >= 5000000:
        return 5
    else:
        return 0

def check_discount_code():
    while True:
        code = input(
            "Enter discount code (0 to skip): "
        ).strip().upper()
        if code == "0" or code == "":
            return 0
        for i in range(len(discount_codes)):
            if code == discount_codes[i][0]:
                print("Discount code accepted!")
                print(
                    "Extra discount:",
                    discount_codes[i][1],
                    "%"
                )
                return discount_codes[i][1]
        print("Invalid discount code.")

def checkout():
    if len(cart) == 0:
        print("Your cart is empty.")
        return False
    show_cart()
    subtotal = calculate_total()
    auto_percent = automatic_discount(subtotal)
    auto_amount = subtotal * auto_percent // 100
    after_auto_discount = subtotal - auto_amount
    code_percent = check_discount_code()
    code_amount = (
        after_auto_discount * code_percent // 100
    )
    total_discount = auto_amount + code_amount
    final_total = subtotal - total_discount
    total_quantity = 0
    for i in range(len(cart)):
        total_quantity += cart[i][4]
    line()
    print("PAYMENT SUMMARY")
    line()
    print("Total items:", total_quantity)
    print("Subtotal:", money(subtotal))
    print(
        "Automatic discount:",
        str(auto_percent) + "%"
    )
    print("Automatic discount amount:", money(auto_amount))
    print(
        "Discount code:",
        str(code_percent) + "%"
    )
    print("Code discount amount:", money(code_amount))
    print("Total discount:", money(total_discount))
    print("Final total:", money(final_total))
    confirm = select_option(
        "CONFIRM PURCHASE",
        ["Yes", "No"]
    )
    if confirm != "Yes":
        print("Checkout cancelled.")
        return False
    receipt_number = random.randint(100000, 999999)
    line()
    print("FINAL RECEIPT")
    line()
    print("Receipt number:", receipt_number)
    line()
    for i in range(len(cart)):
        item = cart[i]
        product = products[item[0]]
        price = product[3]
        quantity = item[4]
        print(f"Item {i + 1}: {product[2]}")
        print("Department:", product[0])
        print("Category:", product[1])
        print("Color:", item[1])
        print("Size:", item[2])
        print("Model:", item[3])
        print("Quantity:", quantity)
        print("Unit price:", money(price))
        print("Item total:", money(price * quantity))
        print("-" * 45)
    line()
    print("Total different items:", len(cart))
    print("Total quantity:", total_quantity)
    print("Subtotal:", money(subtotal))
    print("Automatic discount:", money(auto_amount))
    print("Coupon discount:", money(code_amount))
    print("Total savings:", money(total_discount))
    print("FINAL AMOUNT:", money(final_total))
    print("Order status: Confirmed")
    line()
    print("Thank you for shopping!")
    line()
    cart.clear()
    return True