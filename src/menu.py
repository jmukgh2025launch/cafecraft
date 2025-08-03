import json

def load_menu(path="data/menu.json"):
    with open(path, "r") as file:
        return json.load(file)

def display_menu(menu):
    print("\n--- Café Menu ---")
    for i, (item, info) in enumerate(menu.items(), 1):
        print(f"{i}. {item.title()} - ${info['price']} ({info['category']})")
