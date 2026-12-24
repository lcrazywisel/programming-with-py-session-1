









from data import products
from data import adult_sizes, kids_sizes
from data import men_shoe_sizes, women_shoe_sizes
from data import kids_shoe_sizes, perfume_sizes
from utils import line, money, get_number

def get_sizes(product):
    gender = product[0]
    category = product[1]
    name = product[2]
    if category == "Shoes":
        if gender == "Men":
            return men_shoe_sizes
        elif gender == "Women":
            return women_shoe_sizes
        else:
            return kids_shoe_sizes
    elif category == "Accessories":
        if name == "Perfume":
            return perfume_sizes
        elif name == "Belt":
            return ["85 cm", "95 cm", "105 cm", "115 cm"]
        elif name == "Socks":
            if gender == "Kids":
                return ["Small", "Medium", "Large"]
            else:
                return ["36-39", "40-43", "44-46"]
        elif name == "Hat":
            return ["Small", "Medium", "Large"]
        else:
            return ["One Size"]
    else:
        if gender == "Kids":
            return kids_sizes
        else:
            return adult_sizes

def filter_products(gender, season, category):
    result = []
    for i in range(len(products)):
        product = products[i]
        if product[0] == gender:
            if product[1] == category:
                if product[4] == False:
                    result.append(i)
                elif season == "Autumn & Winter":
                    result.append(i)
    return result

def show_products(product_indexes):
    line()
    print("AVAILABLE PRODUCTS")
    line()
    if len(product_indexes) == 0:
        print("No products found.")
        return None
    for i in range(len(product_indexes)):
        index = product_indexes[i]
        product = products[index]
        print(
            f"{i + 1}. {product[2]}"
            f" | {product[0]}"
            f" | {money(product[3])}"
            f" | Stock: {product[5]}"
        )
    print("0 - Back")
    choice = get_number(
        "Select a product: ",
        0,
        len(product_indexes)
    )
    if choice == 0:
        return None
    return product_indexes[choice - 1]