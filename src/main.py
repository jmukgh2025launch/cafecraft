from menu import load_menu
from order import take_order, calculate_total
from receipt import generate_receipt

def main():
    print("Welcome to CaféCraft!")
    menu = load_menu()
    cart = take_order(menu)
    total = calculate_total(cart)
    print(f"\nTotal: ${total:.2f}")
    generate_receipt(cart, total)
    print("Receipt saved as receipt.txt")

if __name__ == "__main__":
    main()
