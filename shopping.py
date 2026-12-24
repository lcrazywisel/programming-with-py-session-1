









from data import genders, seasons, categories, products
from utils import line, select_option
from products import filter_products, show_products
from cart import add_to_cart

def browse_products():
    while True:
        gender = select_option(
            "SELECT DEPARTMENT",
            genders
        )
        if gender is None:
            return
        while True:
            season = select_option(
                "SELECT SEASON",
                seasons
            )
            if season is None:
                break
            while True:
                category = select_option(
                    "SELECT CATEGORY",
                    categories
                )
                if category is None:
                    break
                while True:
                    available_products = filter_products(
                        gender,
                        season,
                        category
                    )
                    product_index = show_products(
                        available_products
                    )
                    if product_index is None:
                        break
                    add_to_cart(product_index)

def search_products():
    gender = select_option(
        "SEARCH DEPARTMENT",
        ["All Departments"] + genders
    )
    if gender is None:
        return
    season = select_option(
        "SELECT SEARCH SEASON",
        seasons
    )
    if season is None:
        return
    while True:
        line()
        print("PRODUCT SEARCH")
        keyword = input(
            "Enter product or category (0 to return): "
        ).strip().lower()
        if keyword == "0":
            return
        if keyword == "":
            print("Please enter a search keyword.")
            continue
        results = []
        for i in range(len(products)):
            product = products[i]
            if gender != "All Departments":
                if product[0] != gender:
                    continue
            if product[4] == True:
                if season == "Spring & Summer":
                    continue
            for j in range(3):
                if keyword in product[j].lower():
                    results.append(i)
                    break
        if len(results) == 0:
            print("No matching products found.")
        else:
            product_index = show_products(results)
            if product_index is not None:
                add_to_cart(product_index)