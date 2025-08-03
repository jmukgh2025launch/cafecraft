from datetime import datetime

def generate_receipt(cart, total, file_path="receipt.txt"):
    with open(file_path, "w") as f:
        f.write("----- CaféCraft Receipt -----\n")
        f.write(f"Date: {datetime.now()}\n\n")
        for item in cart:
            f.write(f"{item['quantity']} x {item['item'].title()} - ${item['quantity'] * item['price']:.2f}\n")
        f.write(f"\nTotal: ${total:.2f}\n")
        f.write("Thank you for visiting CaféCraft!\n")
