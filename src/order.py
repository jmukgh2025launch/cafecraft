from .menu import display_menu

def take_order(menu):
    cart = []
    while True:
        display_menu(menu)
        choice = input("\nType item name to add (or 'done' to finish): ").lower()
        if choice == 'done':
            break
        if choice in menu:
            quantity = int(input(f"How many {choice}s? "))
            cart.append({
                "item": choice,
                "quantity": quantity,
                "price": menu[choice]["price"]
            })
        else:
            print("That item isn't on the menu. Try again.")
    return cart

def calculate_total(cart):
    return sum(item["price"] * item["quantity"] for item in cart)
