









from data import products, cart, colors, models
from utils import line, money, get_number, select_option
from products import get_sizes

def add_to_cart(product_index):
    product = products[product_index]
    line()
    print("PRODUCT DETAILS")
    print("Department:", product[0])
    print("Category:", product[1])
    print("Product:", product[2])
    print("Price:", money(product[3]))
    print("Available stock:", product[5])
    if product[5] == 0:
        print("Sorry! This product is out of stock.")
        return
    if product[2] == "Perfume":
        color = "Not Applicable"
    else:
        color = select_option(
            "SELECT COLOR",
            colors
        )
        if color is None:
            return
    size = select_option(
        "SELECT SIZE",
        get_sizes(product)
    )
    if size is None:
        return
    model = select_option(
        "SELECT MODEL",
        models
    )
    if model is None:
        return
    quantity = get_number(
        "Enter quantity (0 to cancel): ",
        0,
        product[5]
    )
    if quantity == 0:
        return
    found = False
    for i in range(len(cart)):
        if cart[i][0] == product_index:
            if cart[i][1] == color:
                if cart[i][2] == size:
                    if cart[i][3] == model:
                        cart[i][4] += quantity
                        found = True
                        break
    if found == False:
        cart.append([
            product_index,
            color,
            size,
            model,
            quantity
        ])
    products[product_index][5] -= quantity
    line()
    print("Product successfully added to cart!")
    print("Product:", product[2])
    print("Color:", color)
    print("Size:", size)
    print("Model:", model)
    print("Quantity:", quantity)
    print(
        "Total price:",
        money(product[3] * quantity)
    )

def calculate_total():
    total = 0
    for i in range(len(cart)):
        product_index = cart[i][0]
        price = products[product_index][3]
        quantity = cart[i][4]
        total += price * quantity
    return total

def show_cart():
    line()
    print("YOUR SHOPPING CART")
    line()
    if len(cart) == 0:
        print("Your cart is empty.")
        return
    for i in range(len(cart)):
        item = cart[i]
        product = products[item[0]]
        details = [
            ["Department", product[0]],
            ["Category", product[1]],
            ["Product", product[2]],
            ["Color", item[1]],
            ["Size", item[2]],
            ["Model", item[3]],
            ["Quantity", item[4]],
            ["Unit Price", money(product[3])],
            ["Total Price", money(product[3] * item[4])]
        ]
        print("Item", i + 1)
        print("-" * 40)
        for j in range(len(details)):
            print(
                details[j][0],
                ":",
                details[j][1]
            )
    line()
    print("Subtotal:", money(calculate_total()))

def edit_cart():
    if len(cart) == 0:
        print("Your cart is empty.")
        return
    show_cart()
    choice = get_number(
        "Select item to edit (0 to cancel): ",
        0,
        len(cart)
    )
    if choice == 0:
        return
    index = choice - 1
    item = cart[index]
    product_index = item[0]
    product = products[product_index]
    edit_options = [
        "Change Color",
        "Change Size",
        "Change Model",
        "Change Quantity"
    ]
    while True:
        option = select_option(
            "EDIT PRODUCT",
            edit_options
        )
        if option is None:
            break
        elif option == "Change Color":
            if product[2] == "Perfume":
                print("Color is not applicable.")
                continue
            new_color = select_option(
                "SELECT NEW COLOR",
                colors
            )
            if new_color is not None:
                item[1] = new_color
                print("Color updated successfully.")
        elif option == "Change Size":
            new_size = select_option(
                "SELECT NEW SIZE",
                get_sizes(product)
            )
            if new_size is not None:
                item[2] = new_size
                print("Size updated successfully.")
        elif option == "Change Model":
            new_model = select_option(
                "SELECT NEW MODEL",
                models
            )
            if new_model is not None:
                item[3] = new_model
                print("Model updated successfully.")
        elif option == "Change Quantity":
            old_quantity = item[4]
            maximum_quantity = (
                product[5] + old_quantity
            )
            new_quantity = get_number(
                "Enter new quantity: ",
                1,
                maximum_quantity
            )
            difference = new_quantity - old_quantity
            product[5] -= difference
            item[4] = new_quantity
            print("Quantity updated successfully.")
        for i in range(len(cart)):
            if i != index:
                if cart[i][:4] == item[:4]:
                    cart[i][4] += item[4]
                    cart.pop(index)
                    print("Identical items merged.")
                    show_cart()
                    return
        show_cart()

def remove_from_cart():
    if len(cart) == 0:
        print("Your cart is empty.")
        return
    show_cart()
    choice = get_number(
        "Select item to remove (0 to cancel): ",
        0,
        len(cart)
    )
    if choice == 0:
        return
    index = choice - 1
    item = cart[index]
    product_index = item[0]
    quantity = item[4]
    confirm = select_option(
        "REMOVE THIS PRODUCT?",
        ["Yes", "No"]
    )
    if confirm == "Yes":
        products[product_index][5] += quantity
        cart.pop(index)
        print("Product removed successfully.")
    else:
        print("Removal cancelled.")

def clear_cart():
    if len(cart) == 0:
        print("Your cart is already empty.")
        return
    confirm = select_option(
        "REMOVE ALL PRODUCTS?",
        ["Yes", "No"]
    )
    if confirm == "Yes":
        for i in range(len(cart)):
            product_index = cart[i][0]
            quantity = cart[i][4]
            products[product_index][5] += quantity
        cart.clear()
        print("Shopping cart cleared.")