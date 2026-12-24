









import random
genders = ["Men", "Women", "Kids"]
seasons = [
    "Spring & Summer",
    "Autumn & Winter"
]
categories = [
    "Formal Wear",
    "Casual Wear",
    "Shoes",
    "Accessories"
]
products = [
    ["Men", "Formal Wear", "Suit Jacket", 4500000, False],
    ["Men", "Formal Wear", "Formal Pants", 1800000, False],
    ["Men", "Formal Wear", "Waistcoat", 1500000, False],
    ["Men", "Formal Wear", "Dress Shirt", 1200000, False],
    ["Men", "Formal Wear", "Overcoat", 5800000, True],
    ["Men", "Casual Wear", "Jeans", 1600000, False],
    ["Men", "Casual Wear", "Fabric Pants", 1400000, False],
    ["Men", "Casual Wear", "T-Shirt", 750000, False],
    ["Men", "Casual Wear", "Long Sleeve Shirt", 950000, False],
    ["Men", "Casual Wear", "Hoodie", 1800000, True],
    ["Men", "Shoes", "Sneakers", 3200000, False],
    ["Men", "Shoes", "Crocs", 1500000, False],
    ["Men", "Shoes", "Loafers", 2800000, False],
    ["Men", "Shoes", "Leather Shoes", 3900000, False],
    ["Men", "Shoes", "Ankle Boots", 4200000, True],
    ["Men", "Accessories", "Tie", 450000, False],
    ["Men", "Accessories", "Sunglasses", 1200000, False],
    ["Men", "Accessories", "Perfume", 2500000, False],
    ["Men", "Accessories", "Bow Tie", 350000, False],
    ["Men", "Accessories", "Socks", 180000, False],
    ["Men", "Accessories", "Belt", 650000, False],
    ["Men", "Accessories", "Cufflinks", 850000, False],
    ["Men", "Accessories", "Scarf", 700000, False],
    ["Women", "Formal Wear", "Blazer", 3800000, False],
    ["Women", "Formal Wear", "Dress", 3500000, False],
    ["Women", "Formal Wear", "Skirt", 1400000, False],
    ["Women", "Formal Wear", "Formal Pants", 1700000, False],
    ["Women", "Formal Wear", "Formal Blouse", 1300000, False],
    ["Women", "Formal Wear", "Overcoat", 5500000, True],
    ["Women", "Casual Wear", "Jeans", 1600000, False],
    ["Women", "Casual Wear", "Fabric Pants", 1400000, False],
    ["Women", "Casual Wear", "Long Sleeve Shirt", 950000, False],
    ["Women", "Casual Wear", "Manteau", 2300000, False],
    ["Women", "Casual Wear", "Casual Blouse", 1100000, False],
    ["Women", "Casual Wear", "Hoodie", 1750000, True],
    ["Women", "Shoes", "Sneakers", 3000000, False],
    ["Women", "Shoes", "Crocs", 1400000, False],
    ["Women", "Shoes", "Loafers", 2600000, False],
    ["Women", "Shoes", "Leather Shoes", 3500000, False],
    ["Women", "Shoes", "High Heels", 2900000, False],
    ["Women", "Shoes", "Ankle Boots", 3900000, True],
    ["Women", "Shoes", "Tall Boots", 4800000, True],
    ["Women", "Accessories", "Sunglasses", 1200000, False],
    ["Women", "Accessories", "Perfume", 2800000, False],
    ["Women", "Accessories", "Earrings", 750000, False],
    ["Women", "Accessories", "Bracelet", 850000, False],
    ["Women", "Accessories", "Socks", 180000, False],
    ["Women", "Accessories", "Scarf", 650000, False],
    ["Kids", "Formal Wear", "Girls Dress", 1800000, False],
    ["Kids", "Formal Wear", "Boys Suit", 2600000, False],
    ["Kids", "Casual Wear", "T-Shirt and Pants Set", 1100000, False],
    ["Kids", "Casual Wear", "T-Shirt and Shorts Set", 950000, False],
    ["Kids", "Casual Wear", "Long Sleeve and Pants Set", 1300000, False],
    ["Kids", "Casual Wear", "Hoodie", 1050000, True],
    ["Kids", "Casual Wear", "Winter Jacket", 2200000, True],
    ["Kids", "Shoes", "Sneakers", 1700000, False],
    ["Kids", "Shoes", "Crocs", 950000, False],
    ["Kids", "Shoes", "Leather Shoes", 1900000, False],
    ["Kids", "Shoes", "Ankle Boots", 2400000, True],
    ["Kids", "Accessories", "Socks", 120000, False],
    ["Kids", "Accessories", "Sunglasses", 550000, False],
    ["Kids", "Accessories", "Scarf", 350000, False],
    ["Kids", "Accessories", "Hat", 450000, False],
    ["Kids", "Accessories", "Girls Hair Clip", 150000, False]
]
for i in range(len(products)):
    products[i].append(random.randint(5, 30))
colors = [
    "Black",
    "White",
    "Gray",
    "Navy Blue",
    "Dark Green",
    "Brown",
    "Beige",
    "Cream",
    "Red",
    "Pink",
    "Light Blue",
    "Purple"
]
adult_sizes = [
    "XS", "S", "M", "L", "XL", "XXL", "XXXL"
]
kids_sizes = [
    "1-2 Years",
    "3-4 Years",
    "5-6 Years",
    "7-8 Years",
    "9-10 Years",
    "11-12 Years"
]
men_shoe_sizes = [
    "39", "40", "41", "42", "43", "44", "45", "46"
]
women_shoe_sizes = [
    "35", "36", "37", "38", "39", "40", "41", "42"
]
kids_shoe_sizes = [
    "22", "23", "24", "25", "26", "27", "28",
    "29", "30", "31", "32", "33", "34", "35"
]
perfume_sizes = [
    "30 ml", "50 ml", "100 ml"
]
models = [
    "Original",
    "Classic",
    "Formal",
    "Sport",
    "Casual",
    "Evening",
    "Luxury"
]
cart = []
discount_codes = [
    ["WELCOME10", 10],
    ["VIP20", 20]
]