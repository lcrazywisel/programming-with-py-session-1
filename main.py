









from data import products, cart
from utils import line, get_number, select_option
from shopping import browse_products, search_products
from cart import show_cart, edit_cart
from cart import remove_from_cart, clear_cart
from checkout import checkout

def main():
    line()
    print("WELCOME TO OUR STORE")
    line()
    browse_products()
    while True:
        line()
        print("MAIN MENU")
        line()
        menu = [
            "Continue Shopping",
            "Search Products",
            "View Shopping Cart",
            "Edit Shopping Cart",
            "Remove Product",
            "Clear Shopping Cart",
            "Checkout",
            "Exit"
        ]
        for i in range(len(menu)):
            print(i + 1, "-", menu[i])
        choice = get_number(
            "Enter your choice: ",
            1,
            len(menu)
        )
        if choice == 1:
            browse_products()
        elif choice == 2:
            search_products()
        elif choice == 3:
            show_cart()
        elif choice == 4:
            edit_cart()
        elif choice == 5:
            remove_from_cart()
        elif choice == 6:
            clear_cart()
        elif choice == 7:
            completed = checkout()
            if completed == True:
                break
        elif choice == 8:
            if len(cart) > 0:
                confirm = select_option(
                    "You have items in your cart. Exit?",
                    ["Yes", "No"]
                )
                if confirm != "Yes":
                    continue
                for i in range(len(cart)):
                    product_index = cart[i][0]
                    quantity = cart[i][4]
                    products[product_index][5] += quantity
                cart.clear()
            print("Thank you for visiting Our Shop!")
            break
        
if __name__ == "__main__":
    main()

