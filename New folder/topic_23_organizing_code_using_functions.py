# Organizing Code Using Functions
# Functions help break a program into smaller, reusable pieces.

def greet_user(name):
    """Display a welcome message."""
    print(f"Hello, {name}! Welcome to our program.")

def get_total_price(item_price, quantity):
    """Return the total cost before tax."""
    return item_price * quantity

def add_tax(total_price, tax_rate):
    """Return the total price after adding tax."""
    return total_price + (total_price * tax_rate / 100)

def display_bill(items):
    """Show the list of items and total bill."""
    total = 0
    print("\nYour bill:")
    for item, price in items.items():
        print(f"- {item}: ₹{price}")
        total += price
    print(f"Subtotal: ₹{total}")
    print(f"Final total after tax: ₹{add_tax(total, 5):.2f}")

# Main program
if __name__ == "__main__":
    greet_user("Shivank")

    item1 = 150
    item2 = 280
    quantity1 = 3
    quantity2 = 2

    subtotal1 = get_total_price(item1, quantity1)
    subtotal2 = get_total_price(item2, quantity2)
    final_total = add_tax(subtotal1 + subtotal2, 5)

    print(f"\nItem 1 total: ₹{subtotal1}")
    print(f"Item 2 total: ₹{subtotal2}")
    print(f"Total with 5% tax: ₹{final_total:.2f}")

    cart = {
        "Notebook": 150,
        "Pen": 80,
        "Backpack": 650,
    }
    display_bill(cart)

    print("\nUsing functions makes code easier to read, reuse, and maintain.")
