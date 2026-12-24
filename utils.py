









def line():
    print("=" * 65)

def money(amount):
    return f"{amount:,} Toman"

def get_number(message, minimum, maximum):
    while True:
        value = input(message).strip()
        if value.isdigit():
            number = int(value)
            if minimum <= number <= maximum:
                return number
        print("Invalid input. Please try again.")

def select_option(title, options):
    line()
    print(title)
    line()
    for i in range(len(options)):
        print(i + 1, "-", options[i])
    print("0 - Back")
    choice = get_number(
        "Enter your choice: ",
        0,
        len(options)
    )
    if choice == 0:
        return None
    return options[choice - 1]
